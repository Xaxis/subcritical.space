// Where each claimed contribution stands, then its result at each of the six levels, from
// research/07-verification.md. The standing comes first, so a narrow screen never hides it.
// Every cell shows its status in words and as a mark (filled: passed; half: corrected or narrowed;
// cross: failed; ring: not yet run), so the grid never relies on colour alone.
import { Markdown } from "@/components/Markdown";
import type { VerificationRecord } from "@/lib/verification";

export function VerificationGrid({ record }: { record: VerificationRecord }) {
  return (
    <div className="table-scroll">
      {/* biome-ignore lint/a11y/noNoninteractiveTabindex: a wide table scrolls, and a keyboard must reach it */}
      <div className="table-wrap vgrid-wrap" tabIndex={0}>
        <table className="vgrid">
          <caption className="visually-hidden">
            Each claim's result at each verification level, and its standing
          </caption>
          <thead>
            <tr>
              <th scope="col">Claim</th>
              <th scope="col">Standing</th>
              {record.levels.map((l) => (
                <th key={l} scope="col">
                  {l}
                </th>
              ))}
            </tr>
          </thead>
          <tbody>
            {record.rows.map((r) => (
              <tr key={r.code}>
                <th scope="row">
                  <Markdown md={r.claim} inline />
                </th>
                <td className="vgrid-standing">
                  <span className={`v v-${r.standing.tone}`}>{r.standing.status}</span>
                </td>
                {r.levels.map((c, i) => (
                  <td key={`${r.code}-${record.levels[i]}`}>
                    <span className={`v v-${c.tone}`}>{c.status}</span>
                  </td>
                ))}
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
