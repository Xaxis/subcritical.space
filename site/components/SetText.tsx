// Plain text with the research's notation set for reading (lib/math.ts): for titles and the
// contents list, which do not pass through the Markdown renderer.
import { setMath } from "@/lib/math";

export function SetText({ text }: { text: string }) {
  return (
    <>
      {setMath(text).map((p, i) =>
        typeof p === "string" ? (
          p
        ) : (
          // biome-ignore lint/suspicious/noArrayIndexKey: the pieces of one string never reorder
          <span className="sym" key={i}>
            {p.base}
            {p.sub && <sub>{p.sub}</sub>}
          </span>
        ),
      )}
    </>
  );
}
