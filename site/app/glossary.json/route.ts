// The glossary as data, for the site search: a query that names a defined code or term lists where
// it is defined above the pages that mention it. Built once with the site and fetched only when a
// reader opens the search, like the search index.
import { glossary } from "@/lib/glossary";

export const dynamic = "force-static";

export function GET(): Response {
  const terms = [...glossary()].map(([code, t]) => ({ code, ...t }));
  return Response.json(terms);
}
