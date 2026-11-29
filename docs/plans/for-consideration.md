# Plans for Consideration

Ideas, features, technical approaches, and improvements awaiting evaluation.

---

## [Data sources]

**Date Proposed:** 2026-11-27

**Category:** Architecture

### Description
- Number of sources:
- Which fashion brands: 
    - H&M: paginated json object available (???) need to check how each page is requested
    - Mango: Javascripts rendered more challenging than C&K?
    - Bershka: Sale items cant be found on website (?????)
    - Zara: Can request products in special prizes using requests library and get json object (v1 parameter needs more checking if it changes over time)
    - Charles & Keith: Java-rendered (scrolling down shoes each products that are on sale in the link https://www.charleskeith.com/ph/sale)

- Preliminary Check:
    - H&M: Good only paginated one
    - Mango: Good although complex but has more items
    - Bershka: Denied
    - Zara: Good request is available
    - C&K: Java rendered but has small item pool still worth considering


### Expected Benefits
- All extraction process should be explored (API, Java-rendered, and Non-Java-rendered)
- At least a new weekly activity can be logged either adding more items or removing items, price change, availability of stock


### Potential Drawbacks
- Project complexity if number of sources are too much


### Evaluation
- Type of extraction needed to be done?
- Online website activeness
- Sale instances

### Status
> ![For Consideration](https://img.shields.io/badge/For_Consideration-E5C100)

---

