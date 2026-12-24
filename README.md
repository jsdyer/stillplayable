# Still Playable?

[Open Still Playable?](https://coolcode.ca/stillplayable/) · [Browse the data](web/data/)

Check which game features changed when online services retired, by title and platform, using publisher notices.

<!-- coolcode:guide -->
Compare Forza Horizon 4 and Anthem. The former’s delisting notice preserved play for owners. The latter required an online connection even for solo sessions. Search LAN for legacy local multiplayer examples.
Try UT 2004 vs Alpha to see why an edition matters. Epic allowed offline play for one edition and retired the other entirely. Copy the comparison link to reopen both records.
<!-- /coolcode:guide -->

## Data and methods

Selected service changes by platform, feature and date from official game publisher notices. This is a fixed edition. Source pages can change independently.

[games.json](web/data/games.json) has one record per notice scope and edition, including two system-wide Nintendo entries and the individual titles in the Epic Games retirement notice. Each row identifies publisher, URL, effective date or month, retained functionality, lost feature and limitations. Read the linked notice before buying a used copy. The classifications summarize the change on the date stated. No live service availability is inferred. Add a verified edition with a unique stable id and use the finest date precision the publisher supports. The filters derive their options from the data.

## Using a shared link

Copy link to selection preserves the public record without search text. The standard CoolCode header provides site search, aggregate visit counts by tool ID and the report form. No search text or account information is required. This edition has no scheduled downloads. Updates follow editorial review.

## Expand or customize

Edit the data under `web/data/` and check each source against its original record. Retain the prior edition in Git. For a new edition, revise `config/edition.json`, the visible dates and examples, the scope in `tool.json` and the evidence checks. Update counts only after reconciling changes. Searches run locally in the tab. No account or API key is required. Opening source links contacts the named provider.

Run the following from the repository root with Python 3.12+ and Node 24+. Building uses only local files.

```sh
node --test tests/*.test.mjs
python3 -m unittest discover -s tests -v
python3 scripts/build.py
python3 -m http.server 8000 --directory dist
```

Open http://localhost:8000/ for a local preview. For the browser tests install `python3 -m pip install -r tests/browser-requirements.txt`, then `python3 -m playwright install chromium` and run `python3 tests/browser_smoke.py`. Set CHROMIUM_PATH to use an existing Chromium binary. Pull requests run checks. After review, a push to main runs the tests and publishes the static build through GitHub Pages. Forks need their own Pages configuration and site metadata.
