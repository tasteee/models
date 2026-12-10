"""Run after npm run build: python tests/model-date-viewer-smoke.py /path/to/chromium"""
from functools import partial
from pathlib import Path
import base64
import http.server
import sys
import threading

from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parents[1]
CATALOG = 'https://raw.githubusercontent.com/tasteee/models/main/'
THUMBNAIL = base64.b64decode(
    'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+/aMQAAAAASUVORK5CYII=')
GLB = ROOT / 'agaves/agave-large-a-green.glb'


def item(i, name, category, date=None, date_key='dateAdded', tags=('low-poly',)):
    row = dict(id=str(i), name=name, model=f'models/{i}.glb', thumbnail='sample.png',
               metadata=f'models/{i}.metadata.json', dimensions=dict(width=1, height=i, depth=1),
               triangles=i, category=category, tags=list(tags), searchText=name)
    if date is not None:
        row[date_key] = date
    return row


rows = [
    item(1, 'Tool Unknown', 'tools'),
    item(2, 'Tool 10', 'tools', '2026-12-09T03:00:00Z'),
    item(3, 'Tool Newest', 'tools', '2026-12-10T21:00:00Z', tags=('low-poly', 'favorite-test')),
    item(4, 'Fence Old', 'infrastructure', '2021-02-17T03:00:00Z'),
    item(5, 'Tool 2', 'tools', '2026-12-09T03:00:00Z', 'date_added'),
    item(6, 'Fence Unknown', 'infrastructure', 'invalid'),
    item(7, 'Fence Medium', 'infrastructure', '2026-12-01T16:00:00Z'),
]


def model_names(page, expected):
    expect(page.locator('.grid h2')).to_have_text(expected)


def choose(page, value):
    page.get_by_role('combobox', name='Sort models').click()
    page.get_by_role('option', name=value, exact=True).click()


with http.server.ThreadingHTTPServer(('127.0.0.1', 0), partial(http.server.SimpleHTTPRequestHandler, directory=str(ROOT/'dist'))) as server, sync_playwright() as pw:
    threading.Thread(target=server.serve_forever, daemon=True).start()
    args = ['--no-sandbox', '--disable-dev-shm-usage', '--use-gl=angle', '--use-angle=swiftshader',
            '--enable-unsafe-swiftshader']
    browser = pw.chromium.launch(executable_path=sys.argv[1] if len(sys.argv) > 1 else None, args=args)
    page = browser.new_page(viewport={'width': 1190, 'height': 900}, timezone_id='Pacific/Honolulu', locale='en-US')
    page.set_default_timeout(10000)
    caught = []
    metadata_reads = []
    page.on('pageerror', lambda error: caught.append(str(error)))

    def stub(route):
        rel = route.request.url.removeprefix(CATALOG)
        headers = {'Access-Control-Allow-Origin': '*'}
        if rel == 'catalog.json':
            route.fulfill(json={'assets': rows}, headers=headers)
        elif rel == 'sample.png':
            route.fulfill(body=THUMBNAIL, headers=headers, content_type='image/png')
        elif rel.endswith('.metadata.json'):
            i = rel.split('/')[1].split('.')[0]
            metadata_reads.append(i)
            route.fulfill(json={'name': next(row['name'] for row in rows if row['id'] == i), 'date_added': '2026-12-09T03:00:00Z'},
                          headers=headers)
        elif rel.endswith('.glb') and GLB.is_file():
            route.fulfill(path=GLB, headers=headers, content_type='model/gltf-binary')
        else:
            route.abort()

    page.route(CATALOG+'**', stub)
    page.goto(f'http://127.0.0.1:{server.server_port}/')
    expect(page.get_by_role('status').filter(has_text='7 models')).to_be_visible()
    page.get_by_label('Per page').select_option('5')
    page.get_by_role('button', name='Next', exact=True).click()
    expect(page.get_by_role('navigation', name='Model pages')).to_contain_text('2 / 2')
    choose(page, 'Date added')
    model_names(page, ['Tool Newest', 'Tool 2', 'Tool 10', 'Fence Medium', 'Fence Old'])
    expect(page.get_by_role('navigation', name='Model pages')).to_contain_text('1 / 2')
    page.get_by_role('button', name='Next', exact=True).click()
    model_names(page, ['Fence Unknown', 'Tool Unknown'])
    page.get_by_role('button', name='Sort ascending', exact=True).click()
    model_names(page, ['Fence Old', 'Fence Medium', 'Tool 2', 'Tool 10', 'Tool Newest'])
    page.get_by_role('button', name='Next', exact=True).click()
    model_names(page, ['Fence Unknown', 'Tool Unknown'])
    page.locator('search z-input input').fill('tool')
    model_names(page, ['Tool 2', 'Tool 10', 'Tool Newest', 'Tool Unknown'])
    page.get_by_role('button', name='tools', exact=True).click()
    model_names(page, ['Tool 2', 'Tool 10', 'Tool Newest', 'Tool Unknown'])
    page.get_by_role('button', name='Browse tags', exact=False).click()
    page.get_by_role('button', name='favorite-test', exact=True).click()
    model_names(page, ['Tool Newest'])
    page.get_by_role('button', name='favorite-test', exact=True).click()
    assert metadata_reads == []
    page.get_by_role('button', name='Open 3D preview for Tool 2', exact=True).click()
    stamp = page.get_by_role('complementary', name='Model details').locator('time')
    expect(stamp).to_have_attribute('datetime', '2026-12-09T03:00:00.000Z')
    # Local date would be Dec 8 in the configured browser; show the UTC publication day.
    expect(stamp).to_have_text('Dec 9, 2026')
    if GLB.is_file():
        page.wait_for_function("document.querySelector('model-viewer')?.loaded === true", timeout=15000)
    assert metadata_reads == ['5']
    page.locator('z-dialog.preview z-button[slot=footer]').last.click()
    choose(page, 'Name')
    model_names(page, ['Tool 2', 'Tool 10', 'Tool Newest', 'Tool Unknown'])
    choose(page, 'Date added')
    model_names(page, ['Tool Newest', 'Tool 2', 'Tool 10', 'Tool Unknown'])
    for name in ('Tool Newest', 'Tool 10'):
        page.get_by_role('button', name=f'Favorite {name}', exact=True).click()
    page.get_by_role('group', name='Filter by list').locator('z-button').filter(has_text='Favorites').click()
    model_names(page, ['Tool Newest', 'Tool 10'])
    page.get_by_role('button', name='Sort ascending', exact=True).click()
    model_names(page, ['Tool 10', 'Tool Newest'])
    assert not caught, caught
    browser.close()
    print('Date sort UI, flip, pagination, filters, UTC date in preview, and no eager metadata fetch passed.')
