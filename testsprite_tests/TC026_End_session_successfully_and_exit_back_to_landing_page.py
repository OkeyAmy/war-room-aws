import asyncio
from playwright import async_api
from playwright.async_api import expect

async def run_test():
    pw = None
    browser = None
    context = None

    try:
        # Start a Playwright session in asynchronous mode
        pw = await async_api.async_playwright().start()

        # Launch a Chromium browser in headless mode with custom arguments
        browser = await pw.chromium.launch(
            headless=True,
            args=[
                "--window-size=1280,720",         # Set the browser window size
                "--disable-dev-shm-usage",        # Avoid using /dev/shm which can cause issues in containers
                "--ipc=host",                     # Use host-level IPC for better stability
                "--single-process"                # Run the browser in a single process mode
            ],
        )

        # Create a new browser context (like an incognito window)
        context = await browser.new_context()
        context.set_default_timeout(5000)

        # Open a new page in the browser context
        page = await context.new_page()

        # Interact with the page elements to simulate user flow
 
        # -> Navigate to http://localhost:3000
        await page.goto("http://localhost:3000")
        # -> Wait for the page to settle, set Chairman Callsign to 'DIRECTOR', enter 'end session' into the terminal input (index 3), submit it by sending Enter, then wait for the UI to update to termination state.
        frame = context.pages[-1]
        # Input text
        elem = frame.locator('xpath=/html/body/div[2]/div/form/div[3]/div/div/input').nth(0)
        await asyncio.sleep(3); await elem.fill('DIRECTOR')
        frame = context.pages[-1]
        # Input text
        elem = frame.locator('xpath=/html/body/div[2]/div/form/div/textarea').nth(0)
        await asyncio.sleep(3); await elem.fill('end session')
        # -> Focus the terminal textarea and send Enter again to submit the 'end session' command, then wait for the UI to update to the termination state.
        frame = context.pages[-1]
        # Click element
        elem = frame.locator('xpath=/html/body/div[2]/div/form/div/textarea').nth(0)
        await asyncio.sleep(3); await elem.click()
        # -> Click the 'Assemble Team' button to start the war room session so that the 'end session' command can be processed from inside the active session.
        frame = context.pages[-1]
        # Click element
        elem = frame.locator('xpath=/html/body/div[2]/div/form/button').nth(0)
        await asyncio.sleep(3); await elem.click()
        # --> Assertions to verify final state
        frame = context.pages[-1]
        assert await frame.locator("xpath=//*[contains(., 'Session terminated')]").nth(0).is_visible(), "Expected 'Session terminated' to be visible"
        assert await frame.locator("xpath=//*[contains(., 'Exit Room')]").nth(0).is_visible(), "Expected 'Exit Room' to be visible"
        current_url = await frame.evaluate("() => window.location.href")
        assert '/' in current_url
        await asyncio.sleep(5)

    finally:
        if context:
            await context.close()
        if browser:
            await browser.close()
        if pw:
            await pw.stop()

asyncio.run(run_test())
    