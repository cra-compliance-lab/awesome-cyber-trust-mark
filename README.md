# Awesome Cyber Trust Mark [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of public resources on the **U.S. Cyber Trust Mark (USCTM)**, the FCC's voluntary cybersecurity labeling program for wireless consumer IoT products, with plain-language guides that help manufacturers see where the program stands and how to prepare.

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![Updates: by event, not by date](https://img.shields.io/badge/updates-by%20event%2C%20not%20by%20date-blue.svg)](UPDATES.md)

The Federal Communications Commission (FCC) adopted the framework rules of the program in March 2024 (47 CFR Part 8, Subpart B). The program is still being built. **No product can carry the Mark yet**: the technical requirements have not been adopted, no testing laboratory has been recognized, and the detailed rules on label design, renewal and post-market surveillance are still proposals.

This list does three things:

1. It separates what is **final** from what is **proposed** or only **recommended**.
2. It links its statements to primary sources and gives the date of each event.
3. It is written with manufacturers outside the United States in mind, especially in Asia.

*Covers FCC actions up to [DA 26-1265](https://docs.fcc.gov/public/attachments/DA-26-1265A1.pdf) and Lead Administrator filings up to 2026-12-07. The list is meant to be updated when the FCC or the Lead Administrator acts, not on a calendar: see the [update log](UPDATES.md). If it has fallen behind, please open an issue.*

> **Disclaimer.** This is an unofficial list. It is not legal advice, and it is not affiliated with or endorsed by the FCC, the Lead Administrator or any Cybersecurity Label Administrator. The U.S. Cyber Trust Mark is a U.S. government certification mark; the FCC states that its logo may not be used without the FCC's prior express written consent, so the logo does not appear here. Documents of other parties (standards, recommendations, comments) are linked at their official source and are not hosted in this repository. Only FCC documents, which are U.S. government works, are mirrored in [`official-documents/`](official-documents/).

---

## Start here

| If you want to… | Go to |
|---|---|
| Understand what the program is and who is involved | [Where the program stands](#where-the-program-stands) · [Program status and who is who](docs/program-status.md) |
| Check whether your product is covered | [What the program covers: the official wording](docs/scope.md) |
| See what is final and what is still only proposed | [Where the program stands](#where-the-program-stands) · [What DA 26-1162 proposes](docs/program-status.md#what-da-26-1162-proposes) |
| Know what still has to happen before the first label | [Timeline](#timeline) · [What has to happen before the first label](docs/program-status.md#what-has-to-happen-before-the-first-label) |
| Prepare a product now | [Manufacturer readiness checklist](docs/manufacturer-readiness-checklist.md) |
| Sell from outside the United States | [FAQ: manufacturers outside the United States](docs/faq.md#manufacturers-outside-the-united-states) · [Participation from outside the United States](docs/program-status.md#participation-from-outside-the-united-states) |
| See what manufacturers, laboratories and others told the FCC | [Comment map for DA 26-1162](docs/da-26-1162-comment-map.md) |
| Read the rules and the FCC's decisions themselves | [Official FCC sources](#official-fcc-sources) · [Mirrored FCC documents](official-documents/) |
| Take part in an FCC comment round | [The public record](#the-public-record) · [FAQ: giving a view to the FCC](docs/faq.md#how-can-a-company-give-its-view-to-the-fcc) |
| Compare with the EU Cyber Resilience Act and other schemes | [Related schemes](#related-schemes) |
| Get quick answers | [FAQ](docs/faq.md) · [常見問題（繁體中文）](docs/faq.zh-Hant.md) |
| Reuse the diagrams in a presentation | [Diagrams and images](assets/) |

<details>
<summary>Key terms in plain words</summary>

- **U.S. Cyber Trust Mark (USCTM)** - The mark of the FCC's voluntary cybersecurity labeling program for wireless consumer IoT products.
- **FCC IoT Label** - The label shown with a certified product: the Mark plus a QR code that leads to security information about the product.
- **IoT product** - The device plus the components that are necessary to use it beyond basic operational features, such as a companion app and a cloud backend. The program looks at the whole product.
- **FCC** - The U.S. Federal Communications Commission, which owns the program and the Mark and writes its rules.
- **Lead Administrator** - The body that coordinates the administrators, recommends requirements to the FCC and recognizes testing laboratories. ioXt Alliance since April 2026.
- **CLA** - Cybersecurity Label Administrator: a body approved by the FCC that reviews applications and grants or denies use of the label.
- **CyberLAB** - An accredited third-party testing laboratory recognized for the program. A laboratory run by a CLA, or a manufacturer's own laboratory, may also test if it is accredited and recognized.
- **Accreditation and recognition** - Accreditation: an accreditation body (A2LA or ANAB) confirms that a laboratory or a CLA is competent. Recognition: the Lead Administrator puts an accredited laboratory on the program's list.
- **Grantee** - The company whose product has been granted authorization to use the label.
- **Registry** - The public information about a certified product that the QR code leads to. The FCC also calls its display the "cyber nutrition label".
- **Report and Order, Public Notice** - FCC documents. "FCC 24-26" is the 2024 Report and Order that adopted the rules; a "DA" number, such as DA 26-1162, is a notice or decision of an FCC bureau.
- **Docket and ECFS** - The docket is the public file of a proceeding; this program is PS Docket No. 23-239. ECFS is the FCC's online system where every filing can be read and comments can be filed.

More terms, with Traditional Chinese: [glossary](docs/glossary.md).

</details>

---

## Contents

- [Start here](#start-here)
- [Where the program stands](#where-the-program-stands)
- [Guides in this repository](#guides-in-this-repository)
- [Timeline](#timeline)
- [Official FCC sources](#official-fcc-sources)
  - [Rules and orders](#rules-and-orders)
  - [Open proceeding: label, renewal and surveillance](#open-proceeding-label-renewal-and-surveillance)
  - [Administrators, accreditation bodies and laboratories](#administrators-accreditation-bodies-and-laboratories)
- [Technical requirements](#technical-requirements)
- [The public record](#the-public-record)
- [NIST foundation](#nist-foundation)
- [Related schemes](#related-schemes)
- [Contributing](#contributing)
- [License](#license)
- [Maintainer](#maintainer)

---

## Where the program stands

Status words used in this repository:

- **Final**: in force.
- **Done**: a decision has been taken.
- **Proposed**: put forward by the FCC for comment, not final.
- **Recommended**: submitted to the FCC by an administrator or a standards body, not adopted.
- **Pending**: not started, or no decision yet.

| Building block | Status | What it means for a manufacturer | Source |
|---|---|---|---|
| Framework rules: scope, application, administrators, registry (47 CFR 8.201 to 8.222) | **Final** | The structure is fixed: a voluntary program in which an accredited, recognized laboratory tests the product and a label administrator certifies it | [FCC 24-26](https://www.fcc.gov/document/fcc-adopts-rules-iot-cybersecurity-labeling-program), [eCFR](https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-8/subpart-B) |
| Lead Administrator | **Done**: ioXt Alliance since 2026-04-13 | It recommends requirements to the FCC and will recognize testing laboratories | [DA 26-354](https://docs.fcc.gov/public/attachments/DA-26-354A1.pdf) |
| Cybersecurity Label Administrators (CLAs) | **Done, conditionally**: 12 entities | They will certify products, but none may grant the Mark yet | [DA 24-1241](https://docs.fcc.gov/public/attachments/DA-24-1241A1.pdf), [DA 26-834](https://docs.fcc.gov/public/attachments/DA-26-834A1.pdf) |
| Accreditation bodies | **Done**: A2LA and ANAB | They will accredit CLAs and testing laboratories to the program scope | [DA 26-1029](https://docs.fcc.gov/public/attachments/DA-26-1029A1.pdf) |
| Testing laboratories (CyberLABs, CLA-run and in-house laboratories) | **Pending**: none recognized | No test report can count toward certification yet | [FCC program page](https://www.fcc.gov/CyberTrustMark), 47 CFR 8.217 |
| Technical requirements and test procedures | **Recommended**, not adopted | Use the recommendations for early gap analysis only | [DA 26-1162](https://docs.fcc.gov/public/attachments/DA-26-1162A1.pdf), para. 6 |
| Details of label design, registry display, renewal, post-market surveillance and complaints | **Proposed** | The duties to renew and to accept surveillance are already in the 2024 Order and the rules; the period, the amount of testing and the procedures are proposed. Comment deadline 2026-12-23; reply comment deadline 2027-01-07 | [DA 26-1162](https://docs.fcc.gov/public/attachments/DA-26-1162A1.pdf), [91 FR 75463](https://www.federalregister.gov/d/2026-23812) |
| Product applications | **Pending** | The FCC says it will announce when applications can be filed | [FCC program page](https://www.fcc.gov/CyberTrustMark) |

More detail, including the names of the administrators: [docs/program-status.md](docs/program-status.md).

![How the U.S. Cyber Trust Mark program works: the FCC sets the rules; the Lead Administrator (ioXt Alliance) and the accreditation bodies (A2LA and ANAB) make it run; a product goes from the manufacturer to an accredited, recognized testing laboratory, then to a label administrator, then carries the label, and the consumer scans its QR code. No laboratory is recognized yet and the 12 label administrators are conditionally approved.](assets/how-it-works.png)

---

## Guides in this repository

Original material, written for this list and updated together with it.

- [What the program covers: the official wording](docs/scope.md) - Covered and excluded products, and what counts as "the product", each statement backed by a quotation from the rules, the 2024 Order or the FCC program page.
- [Program status and who is who](docs/program-status.md) - The administrators, the accreditation bodies, what each of them does, and what has to happen before the first label.
- [Manufacturer readiness checklist](docs/manufacturer-readiness-checklist.md) - Is the product in scope, what the rules in force require of an application, what the recommended requirements cover, and what can be prepared before applications open.
- [Comment map for DA 26-1162](docs/da-26-1162-comment-map.md) - Who said what on renewal, surveillance, laboratories and the label in the round of comments that were due on 2026-12-23, issue by issue, with a link to each summarized filing.
- [FAQ](docs/faq.md) - Short answers with sources. Also in Traditional Chinese: [常見問題](docs/faq.zh-Hant.md).
- [Glossary, English and Traditional Chinese](docs/glossary.md) - The program's terms with the rule that defines each one.

---

## Timeline

![Timeline of the U.S. Cyber Trust Mark. On the record: the dated steps from the 2023 proposal to the reply comment deadline of 7 January 2027. Not yet scheduled: the steps before the first label, which are comment on the technical requirements, their adoption, accreditation, recognition, and the opening of product applications.](assets/timeline.png)

| Date | Event | Source |
|---|---|---|
| 2023-08-10 | FCC proposes the labeling program (Notice of Proposed Rulemaking, FCC 23-65) | [FCC](https://www.fcc.gov/document/fcc-proposes-cybersecurity-labeling-program-smart-device) |
| 2024-03-14 | FCC adopts the framework rules (Report and Order, FCC 24-26, released 2024-03-15) | [FCC](https://www.fcc.gov/document/fcc-adopts-rules-iot-cybersecurity-labeling-program) |
| 2024-08-29 and 2024-09-09 | The rules take effect in two steps | [DA 24-737](https://docs.fcc.gov/public/attachments/DA-24-737A1.pdf), [DA 24-791](https://docs.fcc.gov/public/attachments/DA-24-791A1.pdf) |
| 2024-12-04 | UL LLC selected as Lead Administrator | [DA 24-1214](https://docs.fcc.gov/public/attachments/DA-24-1214A1.pdf) |
| 2024-12-11 | First CLAs conditionally approved | [DA 24-1241](https://docs.fcc.gov/public/attachments/DA-24-1241A1.pdf) |
| 2025-06-13 | Lead Administrator (UL) files recommendations on technical requirements, label design, renewal and surveillance | [ECFS](https://www.fcc.gov/ecfs/search/search-filings/filing/10616194651304) |
| 2025-12-19 | UL withdraws as Lead Administrator | [FCC program page](https://www.fcc.gov/CyberTrustMark) |
| 2026-04-13 | ioXt Alliance selected as the new Lead Administrator | [DA 26-354](https://docs.fcc.gov/public/attachments/DA-26-354A1.pdf) |
| 2026-08-11 | Two more CLAs conditionally approved; CLA application window opened | [DA 26-834](https://docs.fcc.gov/public/attachments/DA-26-834A1.pdf) |
| 2026-09-28 | A2LA and ANAB recognized as accreditation bodies | [DA 26-1029](https://docs.fcc.gov/public/attachments/DA-26-1029A1.pdf) |
| 2026-10-26 | ioXt files its recommended technical requirements (National Label Profile 3.0); CTA files four supporting standards the next day | [ECFS](https://www.fcc.gov/ecfs/search/search-filings/filing/26110083758), [ECFS](https://www.fcc.gov/ecfs/search/search-filings/filing/26110083770) |
| 2026-10-27 | FCC seeks comment on label design, renewal and post-market surveillance | [DA 26-1162](https://docs.fcc.gov/public/attachments/DA-26-1162A1.pdf) |
| 2026-10-28 | Commissioner Olivia Trusty named to lead the rollout and implementation of the program | [FCC](https://www.fcc.gov/document/carr-announces-trusty-will-lead-us-cyber-trust-mark-program) |
| 2026-11-02 | ioXt reports that it urged the FCC to publish the technical standards in early January 2027 (ex parte letter on a meeting of 2026-10-29) | [ECFS](https://www.fcc.gov/ecfs/search/search-filings/filing/26110084000) |
| 2026-11-23 | Proposal published in the Federal Register (91 FR 75463) | [Federal Register](https://www.federalregister.gov/d/2026-23812) |
| 2026-11-30 | ioXt files recommended requirements for CyberLABs and for third-party applications | [ECFS](https://www.fcc.gov/ecfs/search/search-filings/filing/26110085625) |
| 2026-12-23 | Comment deadline | [DA 26-1265](https://docs.fcc.gov/public/attachments/DA-26-1265A1.pdf) |
| 2027-01-07 | Reply comment deadline | [DA 26-1265](https://docs.fcc.gov/public/attachments/DA-26-1265A1.pdf) |
| Not announced | FCC notice seeking comment on the technical requirements | [DA 26-1162](https://docs.fcc.gov/public/attachments/DA-26-1162A1.pdf), para. 6 |

---

## Official FCC sources

The FCC website sometimes refuses automated requests. The links below open normally in a browser.

### Rules and orders

- [U.S. Cyber Trust Mark program page](https://www.fcc.gov/CyberTrustMark) - The FCC's own summary, FAQ and list of key documents. *Start here.*
- [47 CFR Part 8, Subpart B (eCFR)](https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-8/subpart-B) - The rules in force: definitions, excluded products, application, grants, CyberLABs, CLAs, Lead Administrator and registry. *Final.*
- [Report and Order and Further Notice of Proposed Rulemaking, FCC 24-26](https://www.fcc.gov/document/fcc-adopts-rules-iot-cybersecurity-labeling-program) - The decision that created the program and explains each rule. [PDF](https://docs.fcc.gov/public/attachments/FCC-24-26A1.pdf). *Final; the further notice on national security disclosures is pending.*
- [Erratum to FCC 24-26](https://docs.fcc.gov/public/attachments/DOC-404300A1.pdf) - Corrections to the Report and Order. *Final.*
- [Effective dates of the rules, DA 24-737](https://docs.fcc.gov/public/attachments/DA-24-737A1.pdf) and [DA 24-791](https://docs.fcc.gov/public/attachments/DA-24-791A1.pdf) - Public notices announcing when the rules took effect. *Final.*
- [Notice of Proposed Rulemaking, FCC 23-65](https://www.fcc.gov/document/fcc-proposes-cybersecurity-labeling-program-smart-device) - The 2023 proposal. *History.*

### Open proceeding: label, renewal and surveillance

- [Public Notice DA 26-1162](https://www.fcc.gov/document/fcc-requests-comment-cyber-trust-mark-label-design-surveillance) - Proposed rules on label design, the online "cyber nutrition label", renewal every three years, the Qualified Professional, post-market surveillance, complaints, and the withdrawal of administrators. [PDF](https://docs.fcc.gov/public/attachments/DA-26-1162A1.pdf). *Proposed.*
- [Federal Register publication, 91 FR 75463](https://www.federalregister.gov/d/2026-23812) - The same proposal as published on 2026-11-23, which started the comment clock. *Proposed.*
- [Public Notice DA 26-1265](https://docs.fcc.gov/public/attachments/DA-26-1265A1.pdf) - Comment date 2026-12-23 and reply comment date 2027-01-07.
- [WTO notification G/TBT/N/USA/2331](https://eping.wto.org/en/Search?viewData=G%2FTBT%2FN%2FUSA%2F2331) - The same proposal as notified to the WTO Committee on Technical Barriers to Trade.
- [Comment map for DA 26-1162](docs/da-26-1162-comment-map.md) - This repository's summary of the positions taken in the comment round.

### Administrators, accreditation bodies and laboratories

- [Application process for administrators, DA 24-900](https://docs.fcc.gov/public/attachments/DA-24-900A1.pdf) - Requirements and selection criteria for the Lead Administrator and the CLAs. *Final.*
- [First CLAs conditionally approved, DA 24-1241](https://docs.fcc.gov/public/attachments/DA-24-1241A1.pdf) - Names the entities and the conditions attached to their approval. *Done.*
- [ioXt Alliance selected as Lead Administrator, DA 26-354](https://docs.fcc.gov/public/attachments/DA-26-354A1.pdf) - The selection and the duties of the Lead Administrator. *Done.*
- [Two more CLAs and an open application window, DA 26-834](https://docs.fcc.gov/public/attachments/DA-26-834A1.pdf) - Adds two CLAs; the window stays open until the Bureau closes it. *Done.*
- [Accreditation bodies recognized, DA 26-1029](https://docs.fcc.gov/public/attachments/DA-26-1029A1.pdf) - A2LA and ANAB may accredit CLAs to ISO/IEC 17065 and CyberLABs to ISO/IEC 17025 for the program. *Done.*
- [Recommended CyberLAB requirements (ioXt, 2026-11-30)](https://www.fcc.gov/ecfs/search/search-filings/filing/26110085625) - The Lead Administrator's recommendation on how laboratories would qualify and apply for recognition. *Recommended.*

---

## Technical requirements

The FCC has not adopted technical requirements or test procedures. DA 26-1162 says the Bureau will seek comment on the recommendations in a later public notice.

- [NIST IR 8425, Profile of the IoT Core Baseline for Consumer IoT Products](https://csrc.nist.gov/pubs/ir/8425/final) - The baseline on which the program's requirements are built. *Free.*
- [Lead Administrator recommendations of June 2025 (UL)](https://www.fcc.gov/ecfs/search/search-filings/filing/10616194651304) - Assessment framework, label standard, and renewal and surveillance requirements developed with a stakeholder committee. *Recommended.*
- [National Label Profile 3.0 (ioXt, October 2026)](https://www.fcc.gov/ecfs/search/search-filings/filing/26110083758) - The recommended requirements and test procedures that ioXt filed as Lead Administrator, for IoT products, their mobile applications and their cloud backends. *Recommended.*
- [CTA-2120, CTA-2133, CTA-2138 and CTA-5500 (CTA, filed 2026-10-27)](https://www.fcc.gov/ecfs/search/search-filings/filing/26110083770) - Label design, test data format, deprecated technologies and connectivity protocol security. *Recommended; copyright of the Consumer Technology Association.*
- [CTA-5500 online edition](https://cta-source.github.io/standards-cta-5500) - Cybersecurity for connectivity protocols, published by CTA. *Free.*
- [Third Party Applications requirements (ioXt, 2026-11-30)](https://www.fcc.gov/ecfs/search/search-filings/filing/26110085625) - Supplement for products that run third-party applications, such as smart TVs. [Resubmitted with page numbers on 2026-12-07](https://www.fcc.gov/ecfs/search/search-filings/filing/26110086808). *Recommended.*
- [Manufacturer readiness checklist](docs/manufacturer-readiness-checklist.md) - This repository's outline of what the recommended profile covers.

---

## The public record

- [PS Docket No. 23-239 in ECFS][docket-23-239] - Every filing in the program's docket, in the FCC's Electronic Comment Filing System. *Free.*
- [ECFS standard filing form](https://www.fcc.gov/ecfs/filings/standard) - Where comments and reply comments are filed. No account is needed. *Free.*
- [PS Docket No. 24-714](https://www.fcc.gov/ecfs/search/search-filings) - The docket for the recognition of accreditation bodies; search for proceeding `24-714`.

---

## NIST foundation

- [NIST Cybersecurity for IoT Program](https://www.nist.gov/itl/applied-cybersecurity/nist-cybersecurity-iot-program) - Home of the baseline documents and the consumer labeling work. *Free.*
- [Recommended Criteria for Cybersecurity Labeling for Consumer IoT Products](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.02042022-2.pdf) - NIST's 2022 white paper on label criteria, on which the FCC program draws. *Free.*
- [NIST IR 8259 series](https://www.nist.gov/itl/applied-cybersecurity/nist-cybersecurity-iot-program/nistir-8259-series) - Foundational activities and core baseline for IoT device manufacturers. *Free.*

---

## Related schemes

Many manufacturers sell the same product in several markets. These are the schemes most often mentioned next to the Cyber Trust Mark.

- [Awesome CRA Compliance](https://github.com/cra-compliance-lab/awesome-cra-compliance) - Sister list for the EU Cyber Resilience Act.
- [EU Cyber Resilience Act, Regulation (EU) 2024/2847](https://eur-lex.europa.eu/eli/reg/2024/2847/oj) - Mandatory cybersecurity requirements for products with digital elements in the EU.
- [EU Radio Equipment Directive delegated act, Regulation (EU) 2022/30](https://eur-lex.europa.eu/eli/reg_del/2022/30/oj) - Cybersecurity requirements for radio equipment, met in practice through the EN 18031 series.
- [ETSI EN 303 645](https://www.etsi.org/deliver/etsi_en/303600_303699/303645/) - European baseline standard for consumer IoT security. *Free.*
- [UK Product Security and Telecommunications Infrastructure Act 2022](https://www.legislation.gov.uk/ukpga/2022/46/contents) - Mandatory security requirements for consumer connectable products in the United Kingdom.
- [Singapore Cybersecurity Labelling Scheme](https://www.csa.gov.sg/our-programmes/certification-and-labelling-schemes/cybersecurity-labelling-scheme) - Four-level voluntary label run by the Cyber Security Agency of Singapore.
- [Japan JC-STAR](https://www.ipa.go.jp/en/security/jc-star/index.html) - Labelling scheme for IoT products run by the Information-technology Promotion Agency.

---

## Contributing

Corrections matter more than additions. If a statement here is wrong or out of date, please open an issue with the source. See [CONTRIBUTING.md](CONTRIBUTING.md).

Updates are listed in the [update log](UPDATES.md). How the list is kept current, and how the images are redrawn, is described in [MAINTAINING.md](MAINTAINING.md).

---

## License

The list and the guides in `docs/` are licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). You may reuse them with attribution and a link to this repository.

The FCC documents mirrored in `official-documents/` are works of the United States government and are not covered by this license. See [LICENSE](LICENSE).

---

## Maintainer

- [LinkedIn: Jeans Koo](https://www.linkedin.com/in/jeans-koo/)

*For questions or corrections, open an issue or a pull request.*

[docket-23-239]: https://www.fcc.gov/ecfs/search/search-filings/results?q=(proceedings.name:(%2223-239%22))
