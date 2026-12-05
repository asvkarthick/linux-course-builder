#!/usr/bin/env python3
"""Screenshot index.html (top + one anchor) with headless Chrome via Playwright.
usage: screenshot.py <course-dir> [anchor ...]     e.g. screenshot.py ~/x-course week3
Output: /tmp/course-shots/*.png"""
import asyncio
import os
import shutil
import sys

from playwright.async_api import async_playwright


async def main():
    course = os.path.abspath(sys.argv[1])
    anchors = [""] + sys.argv[2:]
    os.makedirs("/tmp/course-shots", exist_ok=True)
    exe = shutil.which("google-chrome") or shutil.which("chromium") or None
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=exe) if exe else await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1400, "height": 1000})
        for a in anchors:
            await pg.goto(f"file://{course}/index.html" + (f"#{a}" if a else ""))
            await pg.wait_for_timeout(300)
            out = f"/tmp/course-shots/{a or 'top'}.png"
            await pg.screenshot(path=out)
            print(out)
        n = await pg.evaluate("document.querySelectorAll('section').length")
        print("sections:", n)
        await b.close()


asyncio.run(main())
