// A paper renders one section at a time, so its tables are numbered across the whole paper and a
// reference "@tab:label" reads "Table N" and links to that table, as Pandoc numbers them.
import assert from "node:assert/strict";
import { test } from "node:test";
import { createElement } from "react";
import { renderToStaticMarkup } from "react-dom/server";
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
import { remarkSet, tableNumbers } from "../lib/remark-set.ts";

const first = "Intro.\n\nTable: First {#tab:first}\n\n| A |\n|---|\n| 1 |\n";
const second =
  "As @tab:first and @tab:second show, and @tab:nowhere does not.\n\nTable: Second {#tab:second}\n\n| B |\n|---|\n| 2 |\n";

const html = (md: string, tables?: Map<string, number>) =>
  renderToStaticMarkup(
    createElement(ReactMarkdown, { remarkPlugins: [remarkGfm, [remarkSet, { tables }]] }, md),
  );

test("tables are numbered in the order their captions come, across documents", () => {
  assert.deepEqual(
    [...tableNumbers([first, second])],
    [
      ["first", 1],
      ["second", 2],
    ],
  );
});

test("a reference reads Table N and links to its table, whose caption carries the number", () => {
  const out = html(second, tableNumbers([first, second]));
  assert.match(
    out,
    /As <a href="#tab-first">Table 1<\/a> and <a href="#tab-second">Table 2<\/a> show/,
  );
  assert.match(out, /@tab:nowhere does not/);
  assert.match(
    out,
    /<figure class="table-figure" id="tab-second"><figcaption><strong>Table 2\.<\/strong> Second<\/figcaption>/,
  );
});

test("without numbers a reference and its caption are left as written", () => {
  const out = html(second);
  assert.match(out, /As @tab:first and @tab:second show/);
  assert.match(out, /<figcaption>Second<\/figcaption>/);
});
