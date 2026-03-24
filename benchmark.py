"""
Selenium vs Playwright Benchmark — run it yourself to compare.

Usage:
    pip install selenium playwright
    playwright install
    python benchmark.py
"""

import time
import statistics


def benchmark_playwright(urls):
    """Benchmark Playwright on a list of URLs."""
    from playwright.sync_api import sync_playwright
    
    times = []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        
        for url in urls:
            start = time.time()
            context = browser.new_context()
            page = context.new_page()
            page.goto(url, wait_until="domcontentloaded")
            title = page.title()
            context.close()
            elapsed = time.time() - start
            times.append(elapsed)
        
        browser.close()
    
    return times


def benchmark_selenium(urls):
    """Benchmark Selenium on a list of URLs."""
    from selenium import webdriver
    from selenium.webdriver.chrome.options import Options
    
    opts = Options()
    opts.add_argument("--headless")
    opts.add_argument("--no-sandbox")
    
    times = []
    driver = webdriver.Chrome(options=opts)
    
    for url in urls:
        start = time.time()
        driver.get(url)
        title = driver.title
        elapsed = time.time() - start
        times.append(elapsed)
    
    driver.quit()
    return times


if __name__ == "__main__":
    test_urls = [
        "https://httpbin.org/html",
        "https://example.com",
        "https://jsonplaceholder.typicode.com",
    ] * 3  # 9 total requests

    print(f"Benchmarking {len(test_urls)} page loads...\n")

    # Playwright
    print("Running Playwright...")
    try:
        pw_times = benchmark_playwright(test_urls)
        pw_avg = statistics.mean(pw_times)
        pw_total = sum(pw_times)
        print(f"  Total: {pw_total:.2f}s | Avg: {pw_avg:.2f}s/page")
    except ImportError:
        print("  Playwright not installed: pip install playwright && playwright install")
        pw_total = None

    # Selenium
    print("\nRunning Selenium...")
    try:
        se_times = benchmark_selenium(test_urls)
        se_avg = statistics.mean(se_times)
        se_total = sum(se_times)
        print(f"  Total: {se_total:.2f}s | Avg: {se_avg:.2f}s/page")
    except ImportError:
        print("  Selenium not installed: pip install selenium")
        se_total = None

    # Comparison
    if pw_total and se_total:
        diff = ((se_total - pw_total) / se_total) * 100
        winner = "Playwright" if pw_total < se_total else "Selenium"
        print(f"\n{'='*40}")
        print(f"Winner: {winner} ({abs(diff):.0f}% faster)")
        print(f"Playwright: {pw_total:.2f}s | Selenium: {se_total:.2f}s")
