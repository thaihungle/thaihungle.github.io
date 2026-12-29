# First-author ranking

Builds the data for the page `/first-author-ranking/` (`_pages/first-author-ranking.md`).

## Yearly update

The workflow `.github/workflows/first-author-ranking.yml` runs on 15 January every year. It downloads the latest
[Paper Copilot](https://github.com/papercopilot/paperlists) lists, rebuilds the data and opens a pull request.
The pull request text lists the new top 20 and any new Australian papers. Merge it to publish.

To run it at another time: GitHub → Actions → *Update first-author ranking* → *Run workflow*.

GitHub must be allowed to open pull requests: Settings → Actions → General → Workflow permissions →
tick *Allow GitHub Actions to create and approve pull requests*.

## Run it on your computer

```
python3 scripts/first-author-ranking/build.py --download
```

This downloads about 800 MB into `scripts/first-author-ranking/.data/` (not committed). It needs only Python 3.

## Files

- `build.py`: the build.
- `fixes.json`: hand-made fixes. `alias` merges spellings of one name. `same_person_profiles` merges duplicate
  OpenReview profiles. `neurips_first_author` corrects older NeurIPS papers whose listed first author is wrong.
  `not_australian` holds titles of papers that were found automatically as Australian but are not.
- `australia_checked.json`: Australian papers checked by hand. Each one was checked for an Australian affiliation
  of the first author, and papers of researchers with three or more were checked against the PDF.
  `checked_with_affiliations` in `fixes.json` lists the conference years this check covers. In those years only these papers count for Australia.
  In later years, a paper counts for Australia when the first author lists an Australian affiliation in the paper list.
- `icml_before_2013.json`: ICML 1988–2012 from OpenAlex, which the paper lists do not have.

To add a checked Australian paper, copy an entry in `australia_checked.json` and change it. `person` is the
researcher's name in lower case, for example `"hung le"`. `aid` is the OpenReview id, if there is one.
