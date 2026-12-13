from urllib.parse import urlsplit


def launch_options():
    return {"executable_path": "/usr/bin/chromium", "args": ["--disable-gpu"]}


async def verify(browser):
    async def restrict(route):
        url = urlsplit(route.request.url)
        if url.hostname == "127.0.0.1" and url.port == 18176:
            await route.continue_()
        else:
            await route.abort()

    await browser.contexts[0].route("**/*", restrict)
    await browser.contexts[0].add_init_script("""
        window.__replayEvents = [];
        for (const type of ['keydown', 'keyup']) {
            window.addEventListener(type, () => {
                window.__replayEvents.push([type, performance.now()]);
            }, true);
        }
    """)
