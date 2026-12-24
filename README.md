# Still Playable?

[Open Still Playable?](https://coolcode.ca/stillplayable/) · [Browse the data](web/data/)

Check which game features changed when online services retired, by title and platform, using publisher notices.

<!-- coolcode:guide -->
Compare Forza Horizon 4 and Anthem. The former’s delisting notice preserved play for owners. The latter required an online connection even for solo sessions. Search LAN for legacy local multiplayer examples.
Try UT 2004 vs Alpha to see why an edition matters. Epic allowed offline play for one edition and retired the other entirely. Copy the comparison link to reopen both records.
<!-- /coolcode:guide -->

## Check a shelf

Expand **Check several games at once**, paste one game title per line and choose **Check list**. This local search ignores the single-game filters. It collapses repeated titles and prefers exact matches. If no exact title exists, it looks for whole words together in a title. Choose an edition to read its evidence. Unmatched names carry no availability verdict. Your list stays in this tab, outside shared URLs and CSV downloads.

## Undated PlayStation archive

The [US PlayStation list](https://www.playstation.com/en-us/legal/gameservers/) contains 152 game and companion entries under six headings in this edition. The individual PS4 notice already covers LittleBigPlanet 3, so 151 additional listings join the 52 dated records. Two website links fall outside the game list. The five named exceptions, including [MAG](https://coolcode.ca/stillplayable/#record=sony-ps3-mag), have no offline mode according to Sony. For other titles the listing alone establishes a service retirement. It does not establish precisely which local modes survived.

The archive sometimes mixes platforms. The field `section` preserves the published heading. Labels ending in “list” describe that heading only. A null date in JSON and a blank CSV date both indicate missing shutdown dates. The review date never substitutes for them.

Save the public page as `sony.html` outside the project. Run `python3 scripts/sony_index.py /path/to/sony.html` for a comparison. Check scope, exceptions, changed headings and overlaps with dated notices before using `--write` to rebuild the archive. Review the diff, evidence counts, tests and guide. A new undated entry must have a separate stable identifier and title.

## Data and methods

Selected service changes by platform, feature and date from official game publisher notices. This is a fixed edition. Source pages can change independently.

[games.json](web/data/games.json) has one record per notice scope and edition, including two system-wide Nintendo entries and the individual titles in the Epic Games retirement notice. Each dated row identifies publisher, URL, effective date or month, retained functionality, lost feature and limitations. Read the linked notice before buying a used copy. The classifications summarize the change on the date stated. No live service availability is inferred. Add a verified edition with a unique stable id and use the finest date precision the publisher supports. The filters derive their options from the data.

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
