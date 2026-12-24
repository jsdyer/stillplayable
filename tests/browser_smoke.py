import csv
import os
from pathlib import Path
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.sync_api import sync_playwright

class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory='dist', **kw)
    def log_message(self,*args):
        pass

server = ThreadingHTTPServer(('127.0.0.1',0),Handler)
threading.Thread(target=server.serve_forever,daemon=True).start()
Path('browser-checks').mkdir(exist_ok=True)
with sync_playwright() as pl:
    browser=pl.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'))
    for width in (1280,390,320):
        page=browser.new_page(viewport={'width':width,'height':850},accept_downloads=True)
        page.set_default_timeout(5000)
        errors=[]
        page.on('pageerror',lambda exc:errors.append(str(exc)))
        page.goto('http://127.0.0.1:%s/'%server.server_port)
        page.wait_for_selector('#ready',state='attached')
        def fits():
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),width
        fits()
        page.screenshot(path=f'browser-checks/{width}.png',full_page=True)
        assert 'Delisted' in page.inner_text('#detail')
        page.fill('#q','Anthem')
        assert 'Unplayable' in page.inner_text('#detail')
        page.select_option('#filter','PS4')
        assert 'No matches' in page.inner_text('#detail')
        page.click('#reset')
        page.locator('[data-id="halo-wars-xbox-360"]').click()
        assert 'matchmaking' in page.inner_text('#detail')
        page.fill('#q','GTA Online')
        assert page.locator('#items button').count()==2
        with page.expect_download() as dl: page.click('#export')
        assert len(list(csv.reader(dl.value.path().open())))==3
        page.reload()
        page.wait_for_selector('#ready',state='attached')
        assert 'Grand Theft Auto' in page.inner_text('#detail')
        fits()
        page.locator('[data-pair]').click()
        assert page.locator('.pair > div').count()==2
        assert 'vs=' in page.url
        fits()
        page.reload()
        page.wait_for_selector('#ready',state='attached')
        assert page.locator('.pair > div').count()==2
        page.select_option('#compare select','')
        assert 'vs=' not in page.url
        page.click('#shelf summary')
        page.click('#example')
        assert '4 of 4' in page.inner_text('#summary')
        page.fill('#bulk','MAG\nLittleBigPlanet 3\nprivate example\nMAG')
        page.click('#lookup')
        assert '2 of 3' in page.inner_text('#summary')
        assert 'Availability unknown' in page.inner_text('#batch')
        assert 'private' not in page.url
        assert page.locator('#batch button').count()==3
        page.locator('#batch button').first.click()
        assert 'No offline mode' in page.inner_text('#detail')
        assert 'undated index' in page.inner_text('#detail').lower()
        assert 'null' not in page.inner_text('#detail')
        fits()
        page.click('#clear')
        assert not page.input_value('#bulk')
        page.fill('#q','LittleBigPlanet 3')
        page.locator('#detail .shelf-link').first.click()
        assert '2024' in page.inner_text('#detail')
        fits()
        assert not errors,errors
        page.close()
    browser.close()
server.shutdown()
