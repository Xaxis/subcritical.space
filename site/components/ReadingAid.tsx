"use client";
// For a long read: a thin bar along the top showing how far through the page the reader is; the
// contents marking the section in view, scrolled so that entry stays visible in the sticky list;
// and, on a narrow screen once the folded contents have scrolled away, a button naming the current
// section that opens the contents as a sheet. Without script the page reads the same, without them.
import { useEffect, useRef, useState } from "react";
import { SetText } from "./SetText";

export function ReadingAid({ toc }: { toc: { id: string; text: string }[] }) {
  const bar = useRef<HTMLDivElement>(null);
  const sheet = useRef<HTMLDialogElement>(null);
  const [current, setCurrent] = useState<string | null>(null);
  const [past, setPast] = useState(false);

  useEffect(() => {
    const main = document.querySelector<HTMLElement>(".page-main");
    const side = document.querySelector<HTMLElement>(".toc");
    const folded = document.querySelector<HTMLElement>(".toc-narrow");
    if (!main) return;
    const ids = new Set(toc.map((h) => h.id));
    const heads = [...main.querySelectorAll<HTMLElement>("h2[id]")].filter((h) => ids.has(h.id));
    let active: string | null = null;
    let frame = 0;

    const mark = (id: string | null) => {
      for (const a of document.querySelectorAll<HTMLAnchorElement>(
        ".toc a, .toc-narrow a, .toc-sheet a",
      )) {
        if (decodeURIComponent(a.hash.slice(1)) === id) a.setAttribute("aria-current", "location");
        else a.removeAttribute("aria-current");
      }
      // Keep the marked entry inside the sticky list's own scroll, without moving the page.
      const entry = side?.querySelector<HTMLElement>('a[aria-current="location"]');
      if (side && entry && side.scrollHeight > side.clientHeight + 1) {
        const at =
          entry.getBoundingClientRect().top - side.getBoundingClientRect().top + side.scrollTop;
        if (at < side.scrollTop + 32 || at > side.scrollTop + side.clientHeight - 64) {
          side.scrollTop = at - side.clientHeight / 3;
        }
      }
    };

    const update = () => {
      frame = 0;
      const top = main.getBoundingClientRect().top + window.scrollY;
      const span = Math.max(1, main.offsetHeight - window.innerHeight);
      const done = Math.min(1, Math.max(0, (window.scrollY - top) / span));
      if (bar.current) bar.current.style.transform = `scaleX(${done})`;
      // The section in view is the last heading above a line a third of the way down the screen.
      const line = window.innerHeight / 3;
      let now: string | null = null;
      for (const h of heads) {
        if (h.getBoundingClientRect().top <= line) now = h.id;
        else break;
      }
      setPast(folded ? folded.getBoundingClientRect().bottom < 0 : false);
      if (now === active) return;
      active = now;
      setCurrent(now);
      mark(now);
    };
    const schedule = () => {
      if (!frame) frame = requestAnimationFrame(update);
    };
    update();
    window.addEventListener("scroll", schedule, { passive: true });
    window.addEventListener("resize", schedule);
    return () => {
      window.removeEventListener("scroll", schedule);
      window.removeEventListener("resize", schedule);
      if (frame) cancelAnimationFrame(frame);
    };
  }, [toc]);

  // A tap on the backdrop, or on an entry, closes the sheet; Escape closes it natively.
  useEffect(() => {
    const d = sheet.current;
    if (!d) return;
    const onClick = (e: MouseEvent) => {
      if (e.target === d || (e.target instanceof Element && e.target.closest("a"))) d.close();
    };
    d.addEventListener("click", onClick);
    return () => d.removeEventListener("click", onClick);
  }, []);

  // The sheet's list is drawn with the current entry marked; bring that entry into view on opening.
  const open = () => {
    sheet.current?.showModal();
    const a = sheet.current?.querySelector<HTMLElement>('a[aria-current="location"]');
    a?.scrollIntoView({ block: "center" });
  };
  const name = toc.find((h) => h.id === current)?.text;

  return (
    <>
      <div className="reading-bar" ref={bar} aria-hidden="true" />
      <button
        type="button"
        className="toc-fab"
        data-shown={past ? "" : undefined}
        onClick={open}
        aria-haspopup="dialog"
      >
        <span className="toc-fab-label">Contents</span>
        {name && (
          <span className="toc-fab-now">
            <SetText text={name} />
          </span>
        )}
      </button>
      <dialog className="toc-sheet" ref={sheet} aria-label="Contents">
        <div className="toc-sheet-body">
          <p className="toc-title">Contents</p>
          <ol>
            {toc.map((h) => (
              <li key={h.id}>
                <a href={`#${h.id}`} aria-current={h.id === current ? "location" : undefined}>
                  <SetText text={h.text} />
                </a>
              </li>
            ))}
          </ol>
          <form method="dialog">
            <button type="submit" className="toc-sheet-close">
              Close
            </button>
          </form>
        </div>
      </dialog>
    </>
  );
}
