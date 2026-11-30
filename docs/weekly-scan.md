# Weekly scan: method

## What counts

The item must analyse the **impact or effects of the RRF / NextGenerationEU**. Impact can be:
- macroeconomic, sectoral or regional effects
- effects on reforms, institutions or governance
- effects on the green or digital transition, or on social outcomes
- absorption and implementation, where it bears on impact

The item can be cross-country or about any single member state, and in any of the 24 EU official languages.

Include only items whose existence and basic details (title, source, link) you have seen in search results or fetched pages. Never invent bibliographic details. If a detail is uncertain, write it in "Verification note".

Exclude:
- student theses
- routine news on payments or milestones
- Council decisions and plan documents themselves
- duplicate summaries of a study that is already in the table, unless they add new analysis

## Search order (each week)

1. **Peer-reviewed**: journals such as JCMS, JEPP, Regional Studies, Regulation & Governance, Economic Policy, Journal of European Integration, Comparative European Politics, West European Politics, Social Policy & Administration, Economies, plus RePEc/IDEAS and Google Scholar-type queries.
2. **Working papers**: ECB, IMF, DG ECFIN European Economy Discussion Papers, JRC, national central banks (Banca d'Italia, Banco de España, Banque de France, Bundesbank, Banco de Portugal, Bank of Greece, NBP, BNR, MNB, CNB, HNB, NBS, Lietuvos bankas, etc.), CEPR, NBER, IZA, ZEW, Ifo, CESifo, EUI, LUISS.
3. **Policy briefs / reports**: Bruegel, CEPS, CER, EPC, Jacques Delors Centre, FEPS, OFCE, SWP, Elcano, Funcas, OCPI, UPB, IFO, WIFO, EPRS, ECA, national courts of audit, fiscal councils, bank research.
4. **Press (data-based only)**: FT, Reuters, Politico Europe, Euractiv, The Economist, EDJNet, Openpolis, plus major national outlets.

Run queries in English and in national languages, rotating countries so all 27 are covered over a cycle of a few weeks. Use the local term for the plan, e.g. PNRR (IT/RO), PRTR (ES), PRR (PT), DARP (DE), KPO (PL), NPOO (HR), NPO (CZ), Ελλάδα 2.0 (EL), HET (HU), France Relance (FR).

## Adding entries

Write new entries to a JSON list with these keys: `type`, `title`, `authors`, `year`, `journal`, `link`, `abstract`, `conclusions`, `scope`, `language`, `verification`. Then run:

    python3 scripts/update_table.py new_entries.json

The script skips anything already in the table (same title or same link), appends the rest, keeps every existing row and column, and regenerates the Markdown copy.

Write abstracts and conclusions as your own short paraphrases, never long quotations. Put the abstract and conclusions in English, and keep the original-language title.
