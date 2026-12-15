import argparse
import json
from pathlib import Path
from urllib.parse import urlsplit


def origin(url):
    u = urlsplit(url)
    if (
        u.scheme not in ("http", "https")
        or u.hostname not in ("127.0.0.1", "localhost", "::1")
        or u.username
        or u.password
    ):
        raise ValueError("Only credential-free loopback HTTP(S) URLs are supported")
    return (u.scheme, u.hostname, u.port if u.port is not None else (443 if u.scheme == "https" else 80))


DOM_PROBE = r"""() => {
  const root = document.documentElement;
  const visible = e => e.getClientRects().length > 0 &&
    getComputedStyle(e).visibility !== 'hidden' && getComputedStyle(e).display !== 'none';
  const locate = e => ({tag:e.tagName.toLowerCase(), id:e.id || null,
    testid:e.getAttribute('data-testid') || null});
  const rect = e => { const r=e.getBoundingClientRect(); return {
    x:Math.round(r.x), y:Math.round(r.y), width:Math.round(r.width), height:Math.round(r.height)}; };
  const candidates = Array.from(document.querySelectorAll('body *')).filter(visible);


  const outside = candidates.filter(e=>{
    const r=e.getBoundingClientRect(); return r.width>0 && (r.right>root.clientWidth+1 || r.left < -1);
  }).slice(0,30).map(e=>({...locate(e),rect:rect(e)}));
  const imgs = Array.from(document.images).filter(visible);
  return {viewport:{width:innerWidth,height:innerHeight}, document_width:root.scrollWidth,
    client_width:root.clientWidth, horizontal_overflow_px:Math.max(0,root.scrollWidth-root.clientWidth),
    out_of_view_candidates:outside,
    broken_images:imgs.filter(e=>e.complete && e.naturalWidth===0).slice(0,30).map(locate),
    pending_images:imgs.filter(e=>!e.complete).slice(0,30).map(locate),
    missing_alt_attribute:imgs.filter(e=>!e.hasAttribute('alt')).slice(0,30).map(locate),
    headings:Array.from(document.querySelectorAll('h1,h2,h3,h4,h5,h6')).filter(visible).slice(0,60).map(locate),
    reduced_motion:matchMedia('(prefers-reduced-motion: reduce)').matches};
}"""


def probe(
    url,
    output,
    widths=(360, 768, 1280),
    height=900,
    reduced=False,
    executable=None,
    html=None,
    channel=None,
):
    from playwright.sync_api import sync_playwright

    if (url is None) == (html is None):
        raise ValueError("Specify exactly one URL or standalone HTML file")
    allowed = origin(url) if url is not None else None
    source = Path(html).read_text(encoding="utf-8") if html is not None else None
    output = Path(output)
    output.mkdir(parents=True, exist_ok=False)
    report = {
        "schema": "ui-probe-v1",
        "target": urlsplit(url)._replace(query="", fragment="").geturl() if url else Path(html).name,
        "input_kind": "LOOPBACK_PREVIEW" if url else "OFFLINE_HTML",
        "method": "resting viewport load, no actions",
        "reduced_motion": reduced,
        "limits": [
            "No interaction, contrast, keyboard, semantic correctness, WCAG or GPU assessment.",
            "Lazy/below-fold content can remain untested; overflow and alt signals require review.",
            "Trusted local disposable preview only; interception is not a security sandbox.",
        ],
        "captures": [],
    }
    with sync_playwright() as pw:
        launch = {"headless": True}
        if executable:
            launch["executable_path"] = executable
        if channel:
            launch["channel"] = channel
        browser = pw.chromium.launch(**launch)
        report["browser_version"] = browser.version
        try:
            for w in widths:
                context = browser.new_context(
                    viewport={"width": w, "height": height},
                    reduced_motion="reduce" if reduced else "no-preference",
                    service_workers="block",
                    accept_downloads=False,
                )
                blocked = []
                errors = []
                failed = []
                http_errors = []

                def route_request(route):
                    try:
                        same = origin(route.request.url) == allowed
                    except ValueError:
                        same = False
                    if allowed is not None and same and route.request.method in ("GET", "HEAD"):
                        route.continue_()
                    else:
                        blocked.append(
                            {"method": route.request.method, "reason": "outside allowed origin or method"}
                        )
                        route.abort()

                context.route("**/*", route_request)
                if not hasattr(context, "route_web_socket"):
                    context.close()
                    raise RuntimeError("Use a Playwright version with context.route_web_socket support")
                context.route_web_socket("**/*", lambda ws: ws.close())
                page = context.new_page()
                page.on("pageerror", lambda e: errors.append(str(e)[:300]))
                page.on(
                    "requestfailed",
                    lambda r: failed.append({"type": r.resource_type, "reason": str(r.failure)[:160]}),
                )
                page.on(
                    "response",
                    lambda r: (
                        http_errors.append({"status": r.status, "type": r.request.resource_type})
                        if r.status >= 400
                        else None
                    ),
                )
                item = {"width": w, "height": height, "status": "NOT_TESTED"}
                try:
                    if source is not None:
                        page.set_content(source, wait_until="load", timeout=15000)
                        response = None
                    else:
                        response = page.goto(url, wait_until="domcontentloaded", timeout=15000)
                        if origin(page.url) != allowed:
                            raise RuntimeError("Navigation left permitted origin")
                    page.evaluate(
                        "() => Promise.race([document.fonts.ready, new Promise(r=>setTimeout(r,1000))])"
                    )
                    item["http_status"] = response.status if response else None
                    item["dom"] = page.evaluate(DOM_PROBE)
                    shot = f"viewport-{w}.png"
                    page.screenshot(path=str(output / shot), timeout=10000)
                    item.update(status="CAPTURED", screenshot=shot)
                except Exception as exc:
                    item.update(status="CAPTURE_FAILED", error=str(exc)[:500])
                finally:
                    item.update(
                        blocked_requests=blocked[:30],
                        page_errors=errors[:30],
                        failed_requests=failed[:30],
                        http_errors=http_errors[:30],
                    )
                    report["captures"].append(item)
                    context.close()
        finally:
            browser.close()
    (output / "report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    return report


def main():
    ap = argparse.ArgumentParser(description="Capture evidence for a trusted disposable UI preview.")
    target = ap.add_mutually_exclusive_group(required=True)
    target.add_argument("--url", help="Authorized trusted local preview URL")
    target.add_argument("--html", help="Authorized trusted self-contained HTML; no network resources")
    ap.add_argument("--output", required=True, help="New approved evidence directory (must not exist)")
    ap.add_argument("--widths", nargs="+", type=int, default=[360, 768, 1280])
    ap.add_argument("--height", type=int, default=900)
    ap.add_argument("--reduced-motion", action="store_true")
    browser = ap.add_mutually_exclusive_group()
    browser.add_argument("--browser-executable", help="Optional installed Chromium executable")
    browser.add_argument("--channel", choices=["chrome", "msedge"], help="Use an installed browser channel")
    ap.add_argument(
        "--trusted-preview",
        action="store_true",
        help="Confirm this is a safe disposable local preview; not live production",
    )
    a = ap.parse_args()
    if not a.trusted_preview:
        ap.error("Explicit --trusted-preview is required")
    if (
        not 240 <= a.height <= 2000
        or not 1 <= len(a.widths) <= 8
        or len(set(a.widths)) != len(a.widths)
        or any(not 240 <= w <= 2560 for w in a.widths)
    ):
        ap.error("Use 1–8 unique widths from 240–2560 and height 240–2000")
    try:
        report = probe(
            a.url,
            a.output,
            a.widths,
            a.height,
            a.reduced_motion,
            a.browser_executable,
            html=a.html,
            channel=a.channel,
        )
    except (ValueError, RuntimeError, ImportError, OSError) as e:
        ap.error(str(e))
    print(
        json.dumps(
            {
                "evidence": str(Path(a.output) / "report.json"),
                "captures": [{"width": x["width"], "status": x["status"]} for x in report["captures"]],
            },
            indent=2,
        )
    )
    return 0 if all(x["status"] == "CAPTURED" for x in report["captures"]) else 2


if __name__ == "__main__":
    raise SystemExit(main())
