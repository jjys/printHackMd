
from playwright.sync_api import sync_playwright

def run():
    with sync_playwright() as p:
        # Launch browser - try to use existing chrome installation to avoid download if possible, 
        # but here we use the one we just (partially) downloaded or look for system chrome.
        # Since the download interaction failed/timed out, let's try to specifically point to system Chrome
        # to avoid needing the playwright-bundled chromium.
        
        # Path to Google Chrome on macOS
        executable_path = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
        
        try:
            browser = p.chromium.launch(executable_path=executable_path, headless=True)
        except Exception as e:
            print(f"Failed to launch system Chrome: {e}")
            print("Trying default bundled browser (if available)...")
            browser = p.chromium.launch(headless=True)
            
        page = browser.new_page()
        
        print("Navigating to HackMD...")
        page.goto("https://hackmd.io/BrtGCVMdST-bqj4OWYs0vQ?view", timeout=60000)
        
        # Scroll down to trigger lazy loading of MathJax incrementally
        print("Scrolling incrementally to trigger lazy loading...")
        viewport_height = page.evaluate("window.innerHeight")
        full_height = page.evaluate("document.body.scrollHeight")
        current_pos = 0
        
        while current_pos < full_height:
            current_pos += viewport_height
            page.evaluate(f"window.scrollTo(0, {current_pos})")
            # Wait for potential lazy loading or rendering
            page.wait_for_timeout(1000)
            
            # Re-read height in case it expanded
            new_height = page.evaluate("document.body.scrollHeight")
            if new_height > full_height:
                full_height = new_height
                
        print("Finished scrolling. Expanding all spoiler/details sections...")
        
        # Expand all details elements (HackMD spoilers)
        page.evaluate("""() => {
            const details = document.querySelectorAll('details');
            details.forEach((el) => {
                el.setAttribute('open', 'true');
            });
        }""")
        # Wait a bit for expansion animations if any
        page.wait_for_timeout(2000)

        print("Forcing MathJax update if available...")
        
        # Force MathJax re-process explicitly
        try:
            page.evaluate("""() => {
                if (window.MathJax) {
                    if (window.MathJax.Hub) {
                        // MathJax 2
                        window.MathJax.Hub.Queue(["Typeset", window.MathJax.Hub]);
                    } else if (window.MathJax.typesetPromise) {
                        // MathJax 3
                        window.MathJax.typesetPromise();
                    }
                }
            }""")
            # Wait for manual trigger to possibly finish
            page.wait_for_timeout(5000)
        except Exception as e:
            print(f"Error or Warning triggering MathJax: {e}")

        # Wait for MathJax to render (generic wait again to be safe)
        print("Waiting for formulas to stabilize...")
        try:
            # Wait for any MathJax element to appear, usually .MathJax or .mjx-chtml
            # HackMD view often has .markdown-body and MathJax puts elements inside.
            # Let's wait a fixed amount of time to be safe as well, or wait for specific selector.
            page.wait_for_selector(".MathJax", timeout=20000)
            # Give it a bit more time for all formulas to stabilize
            page.wait_for_timeout(10000) 
        except Exception as e:
            print(f"Warning: Specific math selector wait failed: {e}. continuing after generic wait.")
            page.wait_for_timeout(5000)

        # Print PDF
        output_path = "/Users/jys922/Documents/NCHU/toPdfPython/中興500影像處理筆記-web-playwright.pdf"
        page.pdf(path=output_path, format="A4", print_background=True, margin={"top": "1.2cm", "right": "1.2cm", "bottom": "1.2cm", "left": "1.2cm"})
        
        print(f"PDF saved to {output_path}")
        browser.close()

if __name__ == "__main__":
    run()
