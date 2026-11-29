"use client";
// A preview for every ledger number and citation, so a reader of the paper need not leave it to
// see what a number is or where a source lives. One tip for the page, filled from data attributes
// the server wrote on each link (Num and the citation links in Markdown.tsx). A pointer shows it on
// hover, the keyboard on focus. On touch the first tap shows it and a second tap on the same link
// follows it. Without script the links simply navigate, as before.
import { useEffect, useRef, useState } from "react";

const BASIS: Record<string, string> = {
  measured: "Measured: an independent measurement",
  vendor: "Vendor: a claim by an interested party",
  spec: "Spec: fixed by a rule or a standard",
  design: "Design choice: a choice this design makes",
  assumption: "Assumption: picked where no source fixes it",
  modelled: "Modelled: the output of a published model",
  experiment: "Experiment: a result of this project's experiments",
  derived: "Derived: computed from other numbers in the ledger",
};

interface Tip {
  kind: "num" | "cite" | "term";
  head: string;
  body: string;
  meta: string;
  href: string;
  out?: string;
  basis?: string;
  rect: DOMRect;
}

const SELECTOR = "a.num[data-label], a.cite[data-title], a.term[data-term]";

/** A long author list cut to its first three names. */
function shortAuthors(by?: string): string | undefined {
  if (!by) return by;
  const names = by.split(/\s*[;,]\s*/);
  return names.length > 3 ? `${names.slice(0, 3).join(", ")} et al.` : by;
}

function read(a: HTMLAnchorElement): Tip {
  const d = a.dataset;
  const rect = a.getBoundingClientRect();
  if (a.classList.contains("num")) {
    const from = d.src ? `Source: ${d.src}` : d.formula ? `Computed: ${d.formula}` : "";
    return {
      kind: "num",
      head: a.textContent ?? "",
      body: d.label ?? "",
      meta: from,
      basis: d.basis,
      href: a.href,
      rect,
    };
  }
  if (a.classList.contains("term")) {
    return {
      kind: "term",
      head: `${a.textContent ?? ""}, ${(d.kind ?? "").toLowerCase()}`,
      body: d.term ?? "",
      meta: "",
      href: a.href,
      rect,
    };
  }
  return {
    kind: "cite",
    head: d.title ?? "",
    body: [shortAuthors(d.by), d.year].filter(Boolean).join(", "),
    meta: d.type ?? "",
    href: a.href,
    out: d.out,
    rect,
  };
}

export function Tips() {
  const [tip, setTip] = useState<Tip | null>(null);
  const box = useRef<HTMLDivElement>(null);
  const current = useRef<HTMLAnchorElement | null>(null);
  const timer = useRef(0);

  useEffect(() => {
    const clear = () => window.clearTimeout(timer.current);
    const show = (a: HTMLAnchorElement, delay: number) => {
      clear();
      timer.current = window.setTimeout(() => {
        current.current?.removeAttribute("aria-describedby");
        current.current = a;
        a.setAttribute("aria-describedby", "tip");
        setTip(read(a));
      }, delay);
    };
    const hide = (delay: number) => {
      clear();
      timer.current = window.setTimeout(() => {
        current.current?.removeAttribute("aria-describedby");
        current.current = null;
        setTip(null);
      }, delay);
    };
    const target = (e: Event) =>
      (e.target instanceof Element ? e.target.closest(SELECTOR) : null) as HTMLAnchorElement | null;
    const inTip = (e: Event) => e.target instanceof Node && !!box.current?.contains(e.target);

    const over = (e: PointerEvent) => {
      if (e.pointerType === "touch") return;
      const a = target(e);
      if (a) show(a, a === current.current ? 0 : 220);
      else if (inTip(e)) clear();
    };
    const out = (e: PointerEvent) => {
      if (e.pointerType === "touch") return;
      if (target(e) || inTip(e)) hide(260);
    };
    // Escape puts a focused link's preview away until a link is focused again.
    let dismissed = false;
    const focus = (e: FocusEvent) => {
      const a = target(e);
      if (!a) return;
      dismissed = false;
      show(a, 0);
    };
    const blur = (e: FocusEvent) => {
      if (target(e)) hide(120);
    };
    let touched = false;
    const down = (e: PointerEvent) => {
      touched = e.pointerType === "touch";
    };
    const click = (e: MouseEvent) => {
      const a = target(e);
      if (!a) {
        if (!inTip(e)) hide(0);
        return;
      }
      // On touch, the first tap previews; a second tap on the same link follows it.
      if (touched && current.current !== a) {
        e.preventDefault();
        show(a, 0);
      }
    };
    const key = (e: KeyboardEvent) => {
      if (e.key !== "Escape") return;
      dismissed = true;
      hide(0);
    };
    // Focusing a link below the fold scrolls it into view, so a scroll must not take a focused
    // link's preview away: it is placed again while the link is on screen, and hidden otherwise.
    // Not after Escape, and not on touch, where a tap focuses the link and a scroll means "away".
    const away = () => {
      const f = document.activeElement;
      const a = f instanceof Element ? (f.closest(SELECTOR) as HTMLAnchorElement | null) : null;
      const r = a?.getBoundingClientRect();
      if (a && r && !touched && !dismissed && r.bottom > 0 && r.top < window.innerHeight)
        show(a, 0);
      else hide(0);
    };
    document.addEventListener("pointerover", over);
    document.addEventListener("pointerout", out);
    document.addEventListener("focusin", focus);
    document.addEventListener("focusout", blur);
    document.addEventListener("pointerdown", down, true);
    document.addEventListener("click", click);
    document.addEventListener("keydown", key);
    window.addEventListener("scroll", away, { passive: true });
    window.addEventListener("resize", away);
    return () => {
      clear();
      document.removeEventListener("pointerover", over);
      document.removeEventListener("pointerout", out);
      document.removeEventListener("focusin", focus);
      document.removeEventListener("focusout", blur);
      document.removeEventListener("pointerdown", down, true);
      document.removeEventListener("click", click);
      document.removeEventListener("keydown", key);
      window.removeEventListener("scroll", away);
      window.removeEventListener("resize", away);
    };
  }, []);

  // Below the link, or above it when the screen has no room below; never past either side.
  useEffect(() => {
    const el = box.current;
    if (!el || !tip) return;
    const w = el.offsetWidth;
    const h = el.offsetHeight;
    const pad = 12;
    const left = Math.min(Math.max(pad, tip.rect.left), window.innerWidth - w - pad);
    const below = tip.rect.bottom + 8;
    const top = below + h > window.innerHeight - pad ? tip.rect.top - h - 8 : below;
    el.style.left = `${left}px`;
    el.style.top = `${Math.max(pad, top)}px`;
  }, [tip]);

  return (
    <div
      id="tip"
      ref={box}
      role="tooltip"
      className={`tip tip-${tip?.kind ?? "num"}`}
      hidden={!tip}
    >
      {tip && (
        <>
          <p className="tip-head">{tip.head}</p>
          {tip.body && <p className="tip-body">{tip.body}</p>}
          {tip.basis && (
            <p className={`tip-basis basis-${tip.basis}`}>{BASIS[tip.basis] ?? tip.basis}</p>
          )}
          {tip.meta && <p className="tip-meta">{tip.meta}</p>}
          <p className="tip-links">
            <a href={tip.href}>
              {tip.kind === "num"
                ? "Open in the ledger"
                : tip.kind === "term"
                  ? "Where it is defined"
                  : "In the source list"}
            </a>
            {tip.out && (
              <a href={tip.out} rel="noopener">
                Open the source
              </a>
            )}
          </p>
        </>
      )}
    </div>
  );
}
