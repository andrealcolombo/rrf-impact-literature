# RRF impact literature

A running inventory of studies that analyse the **impact of the Recovery and Resilience Facility (RRF)**. It covers both cross-country and country-specific work, for all 27 member states and in all EU languages.

It is updated automatically every Monday morning (Paris time). Each update adds only new items. Existing rows, including your edits, are never changed or deleted.

## Files

| File | What it is |
|---|---|
| `data/rrf_impact_literature.xlsx` | **Master table.** Download it to open it in Excel. |
| `data/rrf_impact_literature.md` | Read-only copy of the table that you can browse on GitHub. It is regenerated from the Excel file. |
| `docs/weekly-scan.md` | Search method and inclusion criteria used by the weekly update. |
| `scripts/update_table.py` | Script that adds new rows and skips duplicates. |

## The four layers (column "Type")

1. **Peer-reviewed article**
2. **Working paper**: includes central bank, IMF, ECB and DG ECFIN research series
3. **Policy brief / report**: think tanks, official evaluations, auditors, bank research notes
4. **Press / magazine (data-based)**: only analytical pieces or op-eds backed by data on impact. Routine news on payments or milestones is excluded.

Student theses are excluded.

## Columns

Title, Author(s), Year, Journal / series, Link, Abstract, Main conclusions, Type, Scope, Language, Date added, **Verification note**, **Colleague notes**.

The *Verification note* column flags anything that has not yet been checked against the source, such as authors, year or an exact title. Please clear the note once you've checked the item.

The summaries are short paraphrases, not quotations. Always check the original before citing it.

## Papers themselves

The repo stores links (DOI where possible), not PDFs. Most journal articles are copyrighted, so they can't be redistributed here.

## Editing the table (colleagues)

- To edit, download the `.xlsx` file, change it and upload it again (*Add file → Upload files*). Commit straight to `main`.
- **Avoid editing on Monday between 06:30 and 08:00 (Paris time)**, while the update runs. Excel files can't be merged, so two simultaneous edits would overwrite each other.
- You can freely edit cells, add rows, or add your own columns. The update keeps all of them.
- Use the *Colleague notes* column for comments.
