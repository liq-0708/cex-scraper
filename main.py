from playwright.async_api import async_playwright
import asyncio, csv
from playwright_stealth import Stealth
from pathlib import Path

async def main():
    async with Stealth().use_async(async_playwright()) as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        await page.route("**/*.{png,jpg,jpeg,svg,gif}", lambda route: route.abort())
        await page.goto("https://my.webuy.com/")
        await page.wait_for_selector("input[id='predictiveSearchText']")
        search_content = input("Enter the product you want to search: ")
        search_box = page.locator("input[id='predictiveSearchText']")
        await search_box.fill(search_content)
        await search_box.press("Enter")
        data = []
        while True:
            await page.wait_for_selector("div.search-product-card div.card-title")
            await page.wait_for_selector("div.product-prices p.product-main-price")
            
            product_name = await page.locator("div.search-product-card div.card-title").all_inner_texts()
            product_price = await page.locator("div.product-prices p.product-main-price").all_inner_texts()
            product = await page.locator("div.search-product-card div.card-title a").all()
            product_link = []
            for link in product:
                href = await link.get_attribute("href")
                product_link.append(f"https://my.webuy.com/{href}")
            for x in range(len(product_name)):
                item = {
                        "product_name": product_name[x],
                        "price": product_price[x],
                        "link": product_link[x]
                                }
                data.append(item)
            #Next page
            next_button = page.locator("a.cx-algolia-pagination-link").filter(has_text=" › ")
            try:
                await next_button.wait_for(state="visible", timeout=2000)
                if await next_button.is_visible():
                    href_value = await next_button.get_attribute("href")
                    if href_value == "#":
                        break
                    else:
                        old_first_item = await page.locator("div.search-product-card div.card-title").first.inner_text()
                        await next_button.click()
                        await page.wait_for_function(f"document.querySelector('div.search-product-card div.card-title').innerText !== '{old_first_item}'")
                        await page.wait_for_timeout(1000)
            except Exception:
                break
            
        #export to csv
        script_dir = Path(__file__).parent
        file_name = f"webuy_data_{search_content.replace(' ', '_')}.csv"
        file_path = script_dir / file_name
        with open(file_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["product_name", "price", "link"])
            writer.writeheader()
            writer.writerows(data)
        await browser.close()
        print("Total products found: ", len(data))
        print(f"Data has been exported to {file_path}")
        
        

if __name__ == "__main__":
    asyncio.run(main())