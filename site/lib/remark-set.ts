// A remark plugin that sets the research's plain-text notation for reading (lib/math.ts), and turns
// Pandoc's table captions, "Table: ... {#tab:id}" beside a table, into a captioned figure. Code,
// links and their text are left exactly as written. Its imports name their files, so the tests run it.
import { setMath } from "./math.ts";
import { splitTerms, type TermEntry } from "./terms.ts";
import { slugify } from "./text.ts";

interface Node {
  type: string;
  value?: string;
  url?: string;
  children?: Node[];
  data?: { hName?: string; hProperties?: Record<string, string> };
}

const TABLE_REF = /@tab:([a-z0-9][\w-]*)/g;

/** Pandoc's "@tab:label" as "Table N", a link to its table; N counts the tables of the whole
 *  document, which the caller numbers, since a paper renders one section at a time. */
function linkTables(node: Node, tables: Map<string, number>) {
  if (!node.children || SKIP.has(node.type)) return;
  const next: Node[] = [];
  for (const child of node.children) {
    if (child.type !== "text") {
      linkTables(child, tables);
      next.push(child);
      continue;
    }
    const value = child.value ?? "";
    let at = 0;
    for (const m of value.matchAll(TABLE_REF)) {
      const label = m[1] as string;
      const n = tables.get(label);
      if (n === undefined) continue;
      if (m.index > at) next.push({ type: "text", value: value.slice(at, m.index) });
      next.push({
        type: "link",
        url: `#tab-${label}`,
        children: [{ type: "text", value: `Table ${n}` }],
      });
      at = m.index + m[0].length;
    }
    if (at === 0) next.push(child);
    else if (at < value.length) next.push({ type: "text", value: value.slice(at) });
  }
  node.children = next;
}

/** "Table N." before each caption whose table the document numbers. */
function numberCaptions(root: Node, tables: Map<string, number>) {
  for (const node of root.children ?? []) {
    if (node.type !== "tableFigure") continue;
    const n = tables.get((node.data?.hProperties?.id ?? "").replace(/^tab-/, ""));
    const cap = node.children?.[0];
    if (n === undefined || !cap?.children) continue;
    cap.children.unshift(
      { type: "strong", children: [{ type: "text", value: `Table ${n}.` }] },
      { type: "text", value: " " },
    );
  }
}

/** Each table's number, in the order the documents' captions ("{#tab:label}") come. */
export function tableNumbers(docs: string[]): Map<string, number> {
  const out = new Map<string, number>();
  for (const doc of docs)
    for (const m of doc.matchAll(/\{#tab:([a-z0-9][\w-]*)\}/g))
      out.set(m[1] as string, out.size + 1);
  return out;
}

const SKIP = new Set(["code", "inlineCode", "link", "linkReference", "html", "definition", "term"]);

/** Links the codes in every text outside code, links and headings. */
function linkTerms(node: Node, terms: Map<string, TermEntry>) {
  if (!node.children || SKIP.has(node.type) || node.type === "heading") return;
  const next: Node[] = [];
  for (const child of node.children) {
    if (child.type === "text") next.push(...splitTerms(child.value ?? "", terms));
    else {
      linkTerms(child, terms);
      next.push(child);
    }
  }
  node.children = next;
}

function setText(node: Node): Node[] {
  const pieces = setMath(node.value ?? "");
  return pieces.map((p) =>
    typeof p === "string"
      ? { type: "text", value: p }
      : {
          type: "sym",
          data: { hName: "span", hProperties: { className: "sym" } },
          children: [
            { type: "text", value: p.base },
            ...(p.sub
              ? [
                  {
                    type: "sub",
                    data: { hName: "sub" },
                    children: [{ type: "text", value: p.sub }],
                  },
                ]
              : []),
          ],
        },
  );
}

/** The heading's text as written (inline code included), before any setting. */
function raw(node: Node): string {
  if (node.type === "text" || node.type === "inlineCode") return node.value ?? "";
  return (node.children ?? []).map(raw).join("");
}

function walk(node: Node) {
  if (!node.children || SKIP.has(node.type)) return;
  // Anchors are linked from other files, so a heading's id comes from its text as written.
  if (node.type === "heading") {
    node.data = {
      ...node.data,
      hProperties: { ...node.data?.hProperties, id: slugify(raw(node)) },
    };
  }
  const next: Node[] = [];
  for (const child of node.children) {
    if (child.type === "text") next.push(...setText(child));
    else {
      walk(child);
      next.push(child);
    }
  }
  node.children = next;
}

const CAPTION = /^Table:\s*([\s\S]*?)\s*\{#(tab:[\w-]+)\}\s*$/;

/** The caption paragraph's id and its children with the "Table:" and "{#tab:...}" taken off. */
function caption(node: Node): { id: string; children: Node[] } | null {
  if (node.type !== "paragraph" || !node.children?.length) return null;
  const first = node.children[0] as Node;
  const last = node.children.at(-1) as Node;
  if (first.type !== "text" || last.type !== "text") return null;
  const whole = node.children.map((c) => (c.type === "text" ? (c.value ?? "") : "\u0000")).join("");
  const m = CAPTION.exec(whole);
  if (!m) return null;
  const children = node.children.map((c) => ({ ...c }));
  (children[0] as Node).value = (first.value ?? "").replace(/^Table:\s*/, "");
  const end = children.at(-1) as Node;
  end.value = (end.value ?? "").replace(/\s*\{#tab:[\w-]+\}\s*$/, "");
  return { id: (m[2] as string).replace(":", "-"), children };
}

function captions(root: Node) {
  const kids = root.children ?? [];
  const out: Node[] = [];
  for (let i = 0; i < kids.length; i++) {
    const node = kids[i] as Node;
    const cap = caption(node);
    const before = out.at(-1);
    const after = kids[i + 1];
    if (cap && after?.type === "table") {
      out.push(figure(cap, after));
      i++;
    } else if (cap && before?.type === "table") {
      out[out.length - 1] = figure(cap, before);
    } else out.push(node);
  }
  root.children = out;
}

function figure(cap: { id: string; children: Node[] }, table: Node): Node {
  return {
    type: "tableFigure",
    data: { hName: "figure", hProperties: { className: "table-figure", id: cap.id } },
    children: [{ type: "caption", data: { hName: "figcaption" }, children: cap.children }, table],
  };
}

/** Each body cell carries its column's heading, so a phone can show a row as a labelled card. */
function labelCells(node: Node) {
  if (node.type === "table") {
    const [head, ...rows] = node.children ?? [];
    const names = (head?.children ?? []).map((c) => raw(c).trim());
    for (const row of rows) {
      (row.children ?? []).forEach((cell, i) => {
        const name = names[i];
        if (name)
          cell.data = { ...cell.data, hProperties: { ...cell.data?.hProperties, dataLabel: name } };
      });
    }
    return;
  }
  for (const child of node.children ?? []) labelCells(child);
}

export function remarkSet(
  options: { terms?: Map<string, TermEntry>; tables?: Map<string, number> } = {},
) {
  return (tree: Node) => {
    captions(tree);
    labelCells(tree);
    if (options.tables) {
      numberCaptions(tree, options.tables);
      linkTables(tree, options.tables);
    }
    if (options.terms) linkTerms(tree, options.terms);
    walk(tree);
  };
}
