"use client";
// A wide table scrolls sideways inside its frame, and nothing about a clipped table says so. This
// marks each frame that has more to the right, and clears the mark once the reader has scrolled to
// the end, so the CSS can fade the cut edge. The fade lives on the frame's parent, outside the
// scroller: a scroller with a background of its own stalls the deploy's full-page shots
// (tools/lib/scrollers.ts).
import { useEffect } from "react";

export function TableCues() {
  useEffect(() => {
    const frames = [...document.querySelectorAll<HTMLElement>(".table-scroll > .table-wrap")];
    const mark = (f: HTMLElement) => {
      const more = f.scrollWidth - f.clientWidth - f.scrollLeft > 2;
      f.parentElement?.toggleAttribute("data-more", more);
    };
    const all = () => {
      for (const f of frames) mark(f);
    };
    const onScroll = (e: Event) => mark(e.currentTarget as HTMLElement);
    for (const f of frames) f.addEventListener("scroll", onScroll, { passive: true });
    all();
    window.addEventListener("resize", all);
    // A table inside a closed <details> has no width until it opens.
    document.addEventListener("toggle", all, true);
    return () => {
      for (const f of frames) f.removeEventListener("scroll", onScroll);
      window.removeEventListener("resize", all);
      document.removeEventListener("toggle", all, true);
    };
  }, []);
  return null;
}
