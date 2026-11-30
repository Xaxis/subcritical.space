// The research is written in plain text for its own tools (T_b, rho(U), m * T_r, 4.8e+28), and the
// site sets it as a reader expects: subscripts, Greek letters, real operators and powers of ten.
// Pure, so the pages, the contents list and the tests share one rule. Code, links and ledger ids
// never pass through it.

const GREEK: Record<string, string> = {
  alpha: "α",
  beta: "β",
  gamma: "γ",
  delta: "δ",
  epsilon: "ε",
  zeta: "ζ",
  eta: "η",
  theta: "θ",
  kappa: "κ",
  lambda: "λ",
  mu: "μ",
  xi: "ξ",
  rho: "ρ",
  sigma: "σ",
  tau: "τ",
  phi: "φ",
  chi: "χ",
  psi: "ψ",
  omega: "ω",
};
const GREEK_WORD = Object.keys(GREEK).join("|");

/** A piece of set text: plain, or a symbol with an optional subscript. */
export type Piece = string | { base: string; sub?: string };

// One alternation, tried left to right at each position:
//   a symbol with a subscript (T_b, T_resp, psi_k, xi_min, C*_p), not inside a longer word or path;
//   a Greek letter's name standing alone (rho, beta), as a whole word;
//   an operator between spaces (<=, >=, !=, *, ->).
const TOKEN = new RegExp(
  [
    `(?<![\\w/.\\-])((?:${GREEK_WORD})|[A-Za-z]{1,3})(\\*?)_([A-Za-z0-9]{1,8})(?![\\w])`,
    `(?<![\\w/.\\-])(${GREEK_WORD})(?![\\w\\-])`,
    ` (<=|>=|!=|\\*|->) `,
  ].join("|"),
  "g",
);
const OPERATOR: Record<string, string> = { "<=": "≤", ">=": "≥", "!=": "≠", "*": "×", "->": "→" };

const greek = (w: string) => GREEK[w] ?? w;

/** Split text into plain runs and symbols, with operators and Greek names replaced. */
export function setMath(text: string): Piece[] {
  const out: Piece[] = [];
  let plain = "";
  let at = 0;
  for (const m of text.matchAll(TOKEN)) {
    plain += text.slice(at, m.index);
    at = (m.index ?? 0) + m[0].length;
    if (m[1] !== undefined) {
      if (plain) out.push(plain);
      plain = "";
      out.push({ base: greek(m[1]) + (m[2] ?? ""), sub: m[3] as string });
    } else if (m[4] !== undefined) {
      plain += greek(m[4]);
    } else {
      plain += ` ${OPERATOR[m[5] as string]} `;
    }
  }
  plain += text.slice(at);
  if (plain) out.push(plain);
  return out;
}

/** True if setting the text would change it. */
export const hasMath = (text: string) => {
  TOKEN.lastIndex = 0;
  return TOKEN.test(text);
};

const SUP: Record<string, string> = {
  "-": "−",
};

/**
 * A ledger display with e-notation as a power of ten: "4.8e+28 FLOP" is 4.8 × 10^28 FLOP, and
 * "1e+26 FLOP" is 10^26 FLOP. Returns the parts, the exponent apart so a page can raise it.
 */
export function powerOfTen(display: string): { before: string; exp: string; after: string } | null {
  const m = /(-?\d+(?:\.\d+)?)e([+-]?)(\d+)/.exec(display);
  if (!m || m.index === undefined) return null;
  const mantissa = m[1] as string;
  const exp = `${m[2] === "-" ? (SUP["-"] as string) : ""}${String(Number(m[3]))}`;
  const lead = display.slice(0, m.index);
  const before = mantissa === "1" ? `${lead}10` : `${lead}${mantissa} × 10`;
  return { before, exp, after: display.slice(m.index + m[0].length) };
}
