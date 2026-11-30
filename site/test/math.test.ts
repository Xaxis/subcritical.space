// The site sets the research's plain-text notation for reading. These pin what it changes and,
// as much, what it must leave alone: words, paths, ledger ids and file names.
import assert from "node:assert/strict";
import { test } from "node:test";
import { powerOfTen, setMath } from "../lib/math.ts";

const flat = (s: string) =>
  setMath(s)
    .map((p) => (typeof p === "string" ? p : `[${p.base}${p.sub ? `_${p.sub}` : ""}]`))
    .join("");

test("subscripts, Greek names and operators are set", () => {
  assert.equal(flat("T_b < m * T_r"), "[T_b] < m × [T_r]");
  assert.equal(flat("T_r = T_d + T_resp"), "[T_r] = [T_d] + [T_resp]");
  assert.equal(flat("rho(K) <= rho(U)"), "ρ(K) ≤ ρ(U)");
  assert.equal(flat("psi_k over N_d clusters"), "[ψ_k] over [N_d] clusters");
  assert.equal(flat("xi_min and C*_p"), "[ξ_min] and [C*_p]");
  assert.equal(flat("beta is the miss tolerance"), "β is the miss tolerance");
  assert.equal(
    flat("K = chi * r, with chips and chi-squared"),
    "K = χ × r, with chips and chi-squared",
  );
  assert.equal(flat("m -> infinity"), "m → infinity");
});

test("words, paths and identifiers are left as written", () => {
  for (const s of [
    "tools/exp/e04_loop_gain.py",
    "model/parts/040_claims.py",
    "channels_by_discovery",
    "a beta-binomial model",
    "the alphabet and the betacam",
    "2*3 and a*b",
    "snake_case_names",
  ]) {
    assert.equal(flat(s), s, s);
  }
});

test("e-notation becomes a power of ten, and other displays are untouched", () => {
  assert.deepEqual(powerOfTen("4.8e+28 FLOP"), { before: "4.8 × 10", exp: "28", after: " FLOP" });
  assert.deepEqual(powerOfTen("1e+26 FLOP"), { before: "10", exp: "26", after: " FLOP" });
  assert.deepEqual(powerOfTen("2.5e-05"), { before: "2.5 × 10", exp: "−5", after: "" });
  assert.equal(powerOfTen("2.3 years"), null);
  assert.equal(powerOfTen("1,000,000 chips"), null);
});

test("codes link to their entries, and attack ids, assumptions and C* are left alone", async () => {
  const { splitTerms } = await import("../lib/terms.ts");
  const terms = new Map(
    ["D4", "C3", "C12", "E5", "E24", "L3"].map((c) => [c, { kind: "k", name: c, href: `#${c}` }]),
  );
  const linked = (s: string) =>
    splitTerms(s, terms)
      .filter((n) => n.type === "term")
      .map((n) => n.children?.[0]?.value);
  assert.deepEqual(linked("D4 holds; C12 and E5-E24 and L3's verdict."), [
    "D4",
    "C12",
    "E5",
    "E24",
    "L3",
  ]);
  assert.deepEqual(
    linked("attack C3.8, assumption A1.8, C* and C*_p, e05_detection, 1E5, #C3"),
    [],
  );
  assert.deepEqual(linked("E99 and D9 are not in the glossary"), []);
  const parts = splitTerms("see D4.", terms);
  assert.deepEqual(
    parts.map((n) => n.value ?? n.children?.[0]?.value),
    ["see ", "D4", "."],
  );
});

test("matchTerms finds a code or a run of a name, definitions first", async () => {
  const { matchTerms } = await import("../lib/terms.ts");
  const e = (code: string, kind: string, name: string) => ({ code, kind, name, href: `#${code}` });
  const entries = [
    e("C4", "Claim", "A loop-gain estimator at fixed inputs"),
    e("E8", "Experiment", "Loop gain from public curves"),
    e("D2", "Definition", "Loop gain"),
    e("D3", "Definition", "Breakout time"),
  ];
  const codes = (q: string) => matchTerms(q, entries).map((t) => t.code);
  assert.deepEqual(codes("loop gain"), ["D2", "C4", "E8"]);
  assert.deepEqual(codes("d3"), ["D3"]);
  assert.deepEqual(codes(" Breakout  TIME "), ["D3"]);
  assert.deepEqual(codes("lo"), []);
  assert.deepEqual(codes("nothing like it"), []);
});
