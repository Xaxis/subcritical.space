import { NAV, repoLink, SITE } from "@/lib/site";
import { Logo } from "./Logo";

export function Footer() {
  const build = process.env.SUBCRITICAL_BUILD ?? "dev";
  return (
    <footer className="site-footer">
      <div className="wrap footer-row">
        <div>
          <p className="footer-brand">
            <Logo />
            {SITE.name}
          </p>
          <p>
            A design, begun {SITE.started}. Nothing in it has been deployed or tested against a real
            adversary.
          </p>
          <p>
            Text and data{" "}
            <a href={repoLink("LICENSE-CC-BY-4.0")} rel="noopener">
              CC BY 4.0
            </a>
            , code{" "}
            <a href={repoLink("LICENSE")} rel="noopener">
              MIT
            </a>
            . Every number is computed in the open repository and reruns from it. Build{" "}
            <code>{build}</code>.
          </p>
          <p className="footer-privacy">
            Visits are counted with privacy-friendly analytics: no cookies, nothing stored on your
            device unless you opt out, and your IP address used only for a daily anonymous count,
            never stored. To opt out, open any page with <a href="/?ov_ignore=1">?ov_ignore=1</a>,
            which this browser then remembers.
          </p>
        </div>
        <nav aria-label="Footer">
          <ul className="footer-nav">
            <li>
              <a href="/">Home</a>
            </li>
            {NAV.map((n) => (
              <li key={n.href}>
                <a href={n.href}>{n.label}</a>
              </li>
            ))}
            <li>
              <a href="/#findings">What the tests found</a>
            </li>
            <li>
              <a href={SITE.repo} rel="noopener">
                Repository
              </a>
            </li>
          </ul>
        </nav>
      </div>
    </footer>
  );
}
