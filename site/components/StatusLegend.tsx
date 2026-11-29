// What the marks mean, shown wherever they are: each mark with its words, and each level's short
// name spelled out from the record's own column headings. The shapes differ, so colour is never the
// only signal, and credited prior work has a mark of its own rather than a failure's.

const MARKS = [
  ["pass", "passed"],
  ["partial", "passed after a correction, or narrowed"],
  ["prior", "prior work, credited"],
  ["fail", "failed or cut"],
  ["open", "not yet run"],
] as const;

export function StatusLegend({ levels }: { levels?: string[] }) {
  return (
    <div className="legend">
      <ul className="legend-marks" aria-label="What the marks mean">
        {MARKS.map(([tone, words]) => (
          <li key={tone} className={`v v-${tone}`}>
            {words}
          </li>
        ))}
      </ul>
      {levels && levels.length > 0 && (
        <ul className="legend-levels" aria-label="The six levels">
          {levels.map((l) => {
            const m = /^(L\d+)\s+(.*)$/.exec(l);
            return (
              <li key={l}>
                <b>{m ? m[1] : l}</b> {m ? m[2] : ""}
              </li>
            );
          })}
        </ul>
      )}
    </div>
  );
}
