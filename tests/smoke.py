"""Verify the static portfolio in Chromium."""
import os
from playwright.sync_api import sync_playwright, expect
base = os.getenv("BASE_URL", "http://localhost:8000").rstrip("/")
options = {}
if os.getenv("CHROMIUM_PATH"):
    options["executable_path"] = os.environ["CHROMIUM_PATH"]
with sync_playwright() as p:
    b = p.chromium.launch(**options)
    page = b.new_page(viewport={"width":1280,"height":800}, reduced_motion="reduce")
    errors, requests = [], []
    page.on("pageerror", lambda exc: errors.append(str(exc)))
    page.on("request", lambda request: requests.append(request.url))
    page.goto(base)
    expect(page.get_by_role("heading",level=1)).to_be_visible()
    expect(page.locator(".card")).to_have_count(3)
    expect(page.locator("img, video, audio, form, iframe")).to_have_count(0)
    for anchor in ("projetos","motion","sobre"):
        page.locator(f"nav a[href='#{anchor}']").click()
        expect(page).to_have_url(f"{base}/#{anchor}")
    expect(page.locator("#toggle")).to_be_disabled()
    expect(page.locator("#status")).to_contain_text("movimento reduzido")
    page.get_by_role("button", name="Violeta").click()
    expect(page.locator("#canvas")).to_have_attribute("data-palette","violet")
    expect(page.get_by_role("button",name="Violeta")).to_have_attribute("aria-pressed","true")
    expect(page.get_by_role("button",name="Solar")).to_have_attribute("aria-pressed","false")
    page.emulate_media(reduced_motion="no-preference")
    expect(page.locator("#toggle")).to_be_enabled()
    page.locator("#toggle").focus()
    page.locator("#toggle").press("Enter")
    expect(page.locator("#toggle")).to_have_attribute("aria-pressed","true")
    expect(page.locator("#canvas")).to_have_class("canvas playing")
    expect(page.locator(".motion-orb")).to_have_css("animation-name","orbit")
    page.locator("#toggle").click()
    expect(page.locator("#canvas")).to_have_class("canvas")
    page.locator("#toggle").click()
    page.emulate_media(reduced_motion="reduce")
    expect(page.locator("#toggle")).to_be_disabled()
    expect(page.locator("#canvas")).to_have_class("canvas")
    expect(page.locator(".motion-orb")).to_have_css("animation-name","none")
    if os.getenv("SCREENSHOT_DIR"):
        page.screenshot(path=os.path.join(os.environ["SCREENSHOT_DIR"],"desktop.png"),full_page=True)
    for width in (375,768):
        page.set_viewport_size({"width":width,"height":812})
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    page.set_viewport_size({"width":375,"height":812})
    if os.getenv("SCREENSHOT_DIR"):
        page.screenshot(path=os.path.join(os.environ["SCREENSHOT_DIR"],"mobile.png"),full_page=True)
    assert all(url.startswith(base + "/") for url in requests), requests
    assert not errors, errors
    b.close()
print("Desktop, mobile, navigation, palette, motion, reduced motion and local assets: OK")
