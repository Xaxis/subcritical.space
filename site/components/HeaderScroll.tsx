"use client";
// On a phone the header takes two rows, and pinned it held a third of the screen. It slides away
// while the reader scrolls down and returns as soon as they scroll up (CSS applies this only on a
// narrow screen). Keyboard focus inside the header always brings it back.
import { useEffect } from "react";

export function HeaderScroll() {
  useEffect(() => {
    const header = document.querySelector<HTMLElement>(".site-header");
    if (!header) return;
    let last = window.scrollY;
    let frame = 0;
    const update = () => {
      frame = 0;
      const y = window.scrollY;
      if (Math.abs(y - last) < 6) return;
      header.toggleAttribute("data-away", y > last && y > 160);
      last = y;
    };
    const onScroll = () => {
      if (!frame) frame = requestAnimationFrame(update);
    };
    const onFocus = () => header.removeAttribute("data-away");
    window.addEventListener("scroll", onScroll, { passive: true });
    header.addEventListener("focusin", onFocus);
    return () => {
      window.removeEventListener("scroll", onScroll);
      header.removeEventListener("focusin", onFocus);
      if (frame) cancelAnimationFrame(frame);
    };
  }, []);
  return null;
}
