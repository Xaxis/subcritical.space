// The site search's index (Pagefind), built after `next build` from the pages it prerendered.
//
// Where Next leaves a prerendered page depends on how it builds. Plainly, at
// .next/server/app/<path>.html. Under a build adapter (Vercel's, which its build switches on with
// NEXT_ADAPTER_PATH), at .next/server/route-cache/APP_PAGE/<hash>/$/<path>.html, and the adapter
// has already copied public/ into its deployable output, .next/output/static, by the time this
// runs. So the index is built from either layout, each page under the site's own address, and
// written to public/pagefind (what `next start` serves) and, when an adapter's output exists, into
// it as well. Nothing found is an error: a search with no index would fail only in the reader's
// browser.

import { existsSync } from "node:fs";
import { cp, mkdir, readdir, readFile, rm } from "node:fs/promises";
import path from "node:path";
import * as pagefind from "pagefind";

const site = path.join(import.meta.dirname, "..");
const server = path.join(site, ".next", "server");
const SKIP = new Set(["/_not-found", "/_global-error"]);

async function* htmlFiles(dir) {
  if (!existsSync(dir)) return;
  for (const entry of await readdir(dir, { withFileTypes: true })) {
    const p = path.join(dir, entry.name);
    if (entry.isDirectory()) yield* htmlFiles(p);
    else if (entry.name.endsWith(".html")) yield p;
  }
}

/** A prerendered file's address on the site, or null for anything that is not a page. */
function addressOf(file) {
  const rel = path.relative(server, file).split(path.sep).join("/");
  const m =
    /^app\/(.+)\.html$/.exec(rel) ?? /^route-cache\/APP_PAGE\/[0-9a-f]+\/\$\/(.+)\.html$/.exec(rel);
  if (!m) return null;
  const address = m[1] === "index" ? "/" : `/${m[1].replace(/\/index$/, "")}`;
  return SKIP.has(address) ? null : address;
}

const pages = new Map();
for (const root of [path.join(server, "app"), path.join(server, "route-cache", "APP_PAGE")])
  for await (const file of htmlFiles(root)) {
    const address = addressOf(file);
    if (address && !pages.has(address)) pages.set(address, file);
  }
if (!pages.has("/")) {
  console.error(
    `search-index: no prerendered home page under ${server} (looked in app/ and route-cache/APP_PAGE/); found ${pages.size} pages`,
  );
  process.exit(1);
}

const { index } = await pagefind.createIndex({});
for (const [url, file] of [...pages].sort()) {
  const added = await index.addHTMLFile({ url, content: await readFile(file, "utf8") });
  if (added.errors.length > 0) {
    console.error(`search-index: ${url}: ${added.errors.join("; ")}`);
    process.exit(1);
  }
}

const outputs = [path.join(site, "public", "pagefind")];
const adapterStatic = path.join(site, ".next", "output", "static");
if (existsSync(adapterStatic)) outputs.push(path.join(adapterStatic, "pagefind"));
await rm(outputs[0], { recursive: true, force: true });
const written = await index.writeFiles({ outputPath: outputs[0] });
if (written.errors.length > 0) {
  console.error(`search-index: ${written.errors.join("; ")}`);
  process.exit(1);
}
for (const out of outputs.slice(1)) {
  await rm(out, { recursive: true, force: true });
  await mkdir(path.dirname(out), { recursive: true });
  await cp(outputs[0], out, { recursive: true });
}
await pagefind.close();
console.log(
  `search-index: ${pages.size} pages, written to ${outputs.map((o) => path.relative(site, o)).join(" and ")}`,
);
