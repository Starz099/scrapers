from playwright.sync_api import sync_playwright

def go_to_trends():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        print("Navigating to the page...")
        page.goto("https://trends.google.com/trending?geo=IN")
        
        print("We have arrived at the page.")

        page.wait_for_selector('tr[role="row"]')

        print("Data loaded. Extracting the top 10 trends...\n")

        rows = page.locator('tr[role="row"]').all()

        for index, row in enumerate(rows[:25]):
            row_text = row.inner_text()
            
            data_parts = row_text.split('\n')
            
            if len(data_parts) >= 2:
                trend_name = data_parts[0].strip()
                search_volume = data_parts[1].strip()
                print(f"Rank {index + 1}: {trend_name} ({search_volume})")
            else:
                print(f"Rank {index + 1}: Data format unexpected.")
        
        browser.close()

if __name__ == "__main__":
    go_to_trends()