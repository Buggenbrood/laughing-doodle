"""Optional smoke test on host with Playwright and Chromium."""
from shutil import which
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    with pw.chromium.launch(executable_path=which('chromium')) as browser:
        for width in (360, 1280):
            page = browser.new_page(viewport={"width":width,"height":720})
            response = page.goto("http://127.0.0.1:8800/")
            assert response.ok and "no-store" in response.headers['cache-control']
            assert page.locator("strong").all_inner_texts()[:2] == ["47,1 %","40,6 %"]
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
            page.locator('a').first.click()
            assert page.locator('strong').first.inner_text() == '90,0 %'
            page.select_option('select','/')
            page.wait_for_url('http://127.0.0.1:8800/')
            print(width, "OK")
