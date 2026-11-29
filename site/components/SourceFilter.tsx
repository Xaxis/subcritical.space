"use client";
// Search and type filters for the source list. The entries are rendered on the server, so the page
// works without script; this only hides entries that do not match. A link to /sources#key is never
// hidden by a filter the reader did not set.
import { useEffect, useId, useState } from "react";

export function SourceFilter({
  total,
  types,
}: {
  total: number;
  types: { type: string; count: number }[];
}) {
  const [query, setQuery] = useState("");
  const [only, setOnly] = useState<string | null>(null);
  const [shown, setShown] = useState(total);
  const searchId = useId();

  useEffect(() => {
    const words = query.toLowerCase().split(/\s+/).filter(Boolean);
    let n = 0;
    for (const li of document.querySelectorAll<HTMLElement>(".source")) {
      const ok =
        (!only || li.dataset.type === only) && words.every((w) => (li.dataset.q ?? "").includes(w));
      li.hidden = !ok;
      if (ok) n += 1;
    }
    setShown(n);
  }, [query, only]);

  return (
    <div className="lfilter sfilter">
      <label htmlFor={searchId} className="visually-hidden">
        Search the sources
      </label>
      <input
        id={searchId}
        type="search"
        className="lsearch"
        placeholder="Search: author, title, year or key"
        value={query}
        onChange={(e) => setQuery(e.target.value)}
        autoComplete="off"
        spellCheck={false}
      />
      <fieldset className="lbases">
        <legend className="visually-hidden">Show only sources of one type</legend>
        {types.map((t) => (
          <button
            key={t.type}
            type="button"
            className="lbasis"
            aria-pressed={only === t.type}
            onClick={() => setOnly(only === t.type ? null : t.type)}
          >
            {t.type} <span className="mono">{t.count}</span>
          </button>
        ))}
      </fieldset>
      <p className="lshown" aria-live="polite">
        {shown === total
          ? `${total.toLocaleString("en-US")} sources`
          : `${shown.toLocaleString("en-US")} of ${total.toLocaleString("en-US")} sources match`}
      </p>
    </div>
  );
}
