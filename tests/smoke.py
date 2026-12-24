"""Exercise all static routes and the interactive lab in Chromium."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

base = os.getenv("BASE_URL", "http://localhost:8000").rstrip("/")
options = {}
if os.getenv("CHROMIUM_PATH"):
    options["executable_path"] = os.environ["CHROMIUM_PATH"]
routes = ["/", "/estudos/", "/estudos/forma-em-foco/", "/estudos/uma-marca-varias-formas/",
          "/estudos/ritmo-de-cor/", "/laboratorio/", "/sobre/"]
root = Path(__file__).resolve().parents[1]
expected_files = {route.strip("/") + "/index.html" if route != "/" else "index.html" for route in routes} | {"portfolio.css", "app.js", "LICENSE"}
assert {str(p.relative_to(root/"dist")) for p in (root/"dist").rglob("*") if p.is_file()} == expected_files

with sync_playwright() as p:
    browser = p.chromium.launch(**options)
    page = browser.new_page(viewport={"width":1280,"height":800}, reduced_motion="reduce")
    errors, requests = [], []
    page.on("pageerror", lambda exc: errors.append(str(exc)))
    page.on("request", lambda request: requests.append(request.url))
    titles, headings = set(), set()
    for route in routes:
        assert page.goto(base + route).status == 200
        h1 = page.get_by_role("heading", level=1)
        expect(h1).to_have_count(1)
        expect(h1).to_be_visible()
        titles.add(page.title())
        headings.add(h1.inner_text())
        expect(page.locator("nav [aria-current]")).to_have_count(1)
        expect(page.locator("img, video, audio, form, iframe")).to_have_count(0)
        assert "@@" not in page.content()
        for width in (375,768,1280):
            page.set_viewport_size({"width":width,"height":812})
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), (route, width)
        assert page.reload().status == 200
        assert page.url == base + route
    assert len(titles) == len(headings) == 7
    page.goto(base + "/")
    page.keyboard.press("Tab")
    expect(page.locator(".skip")).to_be_focused()
    page.keyboard.press("Enter")
    expect(page.locator("#conteudo")).to_be_focused()
    page.locator("nav a[href='/estudos/']").click()
    expect(page).to_have_url(base + "/estudos/")
    expect(page.locator(".card")).to_have_count(3)
    page.get_by_role("link", name="Forma em foco").click()
    expect(page).to_have_url(base + "/estudos/forma-em-foco/")
    expect(page.locator(".palette-list li")).to_have_count(4)
    expect(page.locator(".study-grid figure")).to_have_count(2)
    page.go_back()
    expect(page).to_have_url(base + "/estudos/")
    page.go_forward()
    expect(page).to_have_url(base + "/estudos/forma-em-foco/")
    page.get_by_role("link", name="Próximo: Uma marca").click()
    expect(page).to_have_url(base + "/estudos/uma-marca-varias-formas/")
    page.locator("nav a[href='/laboratorio/']").click()
    expect(page).to_have_url(base + "/laboratorio/")
    expect(page.locator("#toggle")).to_be_disabled()
    expect(page.locator("#status")).to_contain_text("movimento reduzido")
    expect(page.locator("#canvas")).to_have_attribute("data-palette","solar")
    page.get_by_role("button", name="Salvar amostra A").click()
    expect(page.locator("#sample-a-preview")).to_be_visible()
    page.get_by_role("button", name="Violeta").click()
    page.get_by_role("button", name="Diagonal").click()
    page.get_by_role("button", name="Rápida").click()
    expect(page.locator("#canvas")).to_have_attribute("data-palette","violet")
    expect(page.locator("#canvas")).to_have_attribute("data-layout","diagonal")
    expect(page.locator("#canvas")).to_have_attribute("data-speed","fast")
    expect(page.get_by_role("button",name="Violeta")).to_have_attribute("aria-pressed","true")
    page.get_by_role("button", name="Salvar amostra B").click()
    expect(page.locator("#sample-a-description")).to_contain_text("Solar")
    expect(page.locator("#sample-b-description")).to_contain_text("Violeta")
    expect(page.locator("#sample-b-preview")).to_have_attribute("data-layout","diagonal")
    page.get_by_role("button", name="Aplicar A").click()
    expect(page.locator("#canvas")).to_have_attribute("data-palette","solar")
    page.get_by_role("button", name="Aplicar B").click()
    expect(page.locator("#canvas")).to_have_attribute("data-palette","violet")
    page.emulate_media(reduced_motion="no-preference")
    expect(page.locator("#toggle")).to_be_enabled()
    page.locator("#toggle").focus()
    page.locator("#toggle").press("Enter")
    expect(page.locator("#toggle")).to_have_attribute("aria-pressed","true")
    expect(page.locator("#canvas")).to_have_class("canvas playing")
    expect(page.locator("#canvas .motion-orb")).to_have_css("animation-duration","2s")
    expect(page.locator("#sample-b-preview .motion-orb")).to_have_css("animation-name","none")
    page.emulate_media(reduced_motion="reduce")
    expect(page.locator("#toggle")).to_be_disabled()
    expect(page.locator("#canvas")).to_have_class("canvas")
    expect(page.locator("#canvas .motion-orb")).to_have_css("animation-name","none")
    page.get_by_role("button", name="Restaurar padrão").click()
    expect(page.locator("#canvas")).to_have_attribute("data-layout","balanced")
    page.get_by_role("button", name="Limpar amostras").click()
    expect(page.locator("#sample-a-preview")).to_be_hidden()
    expect(page.get_by_role("button", name="Aplicar B")).to_be_disabled()
    for width in (375,768,1280):
        page.set_viewport_size({"width":width,"height":812})
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    if os.getenv("SCREENSHOT_DIR"):
        page.screenshot(path=os.path.join(os.environ["SCREENSHOT_DIR"],"lab-desktop.png"),full_page=True)
        page.goto(base + "/estudos/forma-em-foco/")
        page.screenshot(path=os.path.join(os.environ["SCREENSHOT_DIR"],"study-desktop.png"),full_page=True)
        page.set_viewport_size({"width":375,"height":812})
        page.screenshot(path=os.path.join(os.environ["SCREENSHOT_DIR"],"study-mobile.png"),full_page=True)
    assert all(url.startswith(base + "/") for url in requests), requests
    assert not errors, errors
    browser.close()
print("Seven deep links, unique titles/headings, desktop and mobile, keyboard, history, lab, sample comparison, reduced motion, allowlist, local-only requests: OK")
