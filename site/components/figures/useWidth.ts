"use client";
// A figure drawn at its real width in CSS pixels, so its text is the size the stylesheet says on a
// phone as on a desktop; a viewBox scaled to fit shrank tick labels to about six pixels on a phone.
// Until it is measured (and without script) the figure keeps its design width and scales.
import { type RefObject, useEffect, useState } from "react";

export function useWidth(ref: RefObject<Element | null>, design: number, min = 280): number {
  const [w, setW] = useState(design);
  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    const read = () => setW(Math.max(min, Math.round(el.getBoundingClientRect().width)));
    read();
    const ro = new ResizeObserver(read);
    ro.observe(el);
    return () => ro.disconnect();
  }, [ref, min]);
  return w;
}
