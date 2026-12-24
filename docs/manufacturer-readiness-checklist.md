# Manufacturer readiness checklist

Part of [Awesome Cyber Trust Mark](../README.md). For what the list covers and what has changed, see the [update log](../UPDATES.md).

The U.S. Cyber Trust Mark program is not open for applications yet. A manufacturer can still prepare, because the scope, the application duties and the registry content are already in the rules, and the recommendations filed with the FCC give an early view of what a test may look at.

Each item below is marked with its status:

- **Rule**: in force (47 CFR Part 8, Subpart B).
- **Proposed**: in Public Notice DA 26-1162, not final.
- **Recommended**: in the Lead Administrator's National Label Profile 3.0, not adopted by the FCC.

This checklist is a preparation aid. It does not replace the rules or the requirements documents, and it is not legal advice.

## Contents

- [Step 1. Check that the product is in scope](#step-1-check-that-the-product-is-in-scope)
- [Step 2. Draw the product boundary](#step-2-draw-the-product-boundary)
- [Step 3. Know what the application requires](#step-3-know-what-the-application-requires)
- [Step 4. See what the recommended requirements cover](#step-4-see-what-the-recommended-requirements-cover)
- [Step 5. Plan for the time after certification](#step-5-plan-for-the-time-after-certification)
- [Step 6. Start now with work that will not be wasted](#step-6-start-now-with-work-that-will-not-be-wasted)
- [What not to do yet](#what-not-to-do-yet)

## Step 1. Check that the product is in scope

**Rule.** Sources: 47 CFR 8.203 and 8.204; [FCC program page](https://www.fcc.gov/CyberTrustMark).

- [ ] The product is intended primarily for consumer use, not for enterprise or industrial use.
- [ ] The device connects to the internet, can intentionally emit radiofrequency energy, has at least one sensor or actuator, and has at least one network interface such as Wi-Fi or Bluetooth.
- [ ] It is not a medical device regulated by the U.S. Food and Drug Administration.
- [ ] It is not a motor vehicle or motor vehicle equipment regulated by the National Highway Traffic Safety Administration.
- [ ] It is not a wired-only device, a personal computer, a smartphone or a router. The 2024 Order and the FCC program page leave these outside the program's initial scope.
- [ ] Neither the product nor its producer falls under the exclusions in 47 CFR 8.204:
  - equipment on the FCC Covered List;
  - products made by an entity on the Covered List, the Department of Commerce Entity List or the Department of Defense list of Chinese military companies, or by its affiliates or subsidiaries;
  - products made by an entity owned or controlled by, or affiliated with, a person or entity suspended or debarred from federal procurement;
  - products that contain devices or product components made by an entity on one of the three lists named above, or by its affiliates or subsidiaries.
- [ ] The supply chain has been checked against the last point. The exclusion reaches components, so module and component suppliers matter.

The exact words of the rules and of the 2024 Order for each of these points are in [scope.md](scope.md).

An affiliate is a person that owns or controls, is owned or controlled by, or is under common ownership or control with another person. Owning means an equity interest of more than 10 percent (47 CFR 8.203(a)).

## Step 2. Draw the product boundary

**Rule.** Source: 47 CFR 8.203(j) and (m).

The program certifies an "IoT product": the device plus the product components that are necessary to use it beyond basic operational features. The rules name three types of component: specialty networking or gateway hardware, companion application software, and backends such as cloud services. External third-party components outside the manufacturer's control are excluded.

- [ ] List every part of the product: device, firmware, companion applications for each platform, cloud services, hubs or gateways.
- [ ] For each part, record who develops it and who operates it (your company, a design or manufacturing partner, a cloud provider).
- [ ] For each part, record how its version is identified.
- [ ] Mark components that are shared with other products. The rules allow features and interfaces that serve other products to be treated as separate from the product, through risk assessment.

![What the program covers: the IoT product includes the device and the gateway hardware, companion app and backend that are necessary to use it; examples of covered products; what is outside the product; and what is not covered.](../assets/what-is-certified.png)

## Step 3. Know what the application requires

**Rule.** Sources: 47 CFR 8.208 and 8.222.

The application goes to a Cybersecurity Label Administrator (CLA), after testing by an accredited laboratory that the Lead Administrator has recognized. The 2024 Order allows three kinds of laboratory: a CyberLAB, a CLA-run laboratory, or the applicant's own in-house laboratory (FCC 24-26, paras. 55, 72 and 81).

- [ ] **Test data** signed by the person who performed or supervised the tests (8.208(j)).
- [ ] **A declaration under penalty of perjury** (8.208(c)) that, among other points:
  - the product meets all requirements of the program;
  - the applicant and the product are not covered by the exclusions in 8.204;
  - the applicant has taken every reasonable measure to create a securable product;
  - until the support period end date disclosed in the registry, the applicant will diligently identify critical vulnerabilities and promptly issue software updates correcting them.
- [ ] **A support period end date**, which must be disclosed (8.208(f)).
- [ ] **An agent in the United States for service of process**, with a signed attestation. The agent must be kept until at least one year after the later of two dates: the end of all marketing and importation of the product in the United States, or the conclusion of any FCC-related proceeding involving the product (8.208(i)). An applicant located in the United States may name itself.
- [ ] **Registry information** to be published for consumers (8.222(b)):
  - product name and manufacturer name;
  - date of authorization and its current status;
  - name and contact information of the CLA, and name of the laboratory;
  - how to change the default password, or a statement that it cannot be changed;
  - how to configure the device securely;
  - whether updates are automatic, and how to get them if they are not;
  - the date until which security updates are promised, or a statement that the product is unsupported;
  - whether a hardware bill of materials and a software bill of materials are maintained.

**Proposed.** DA 26-1162 would add a list of data elements that every application must contain, including a test report from an accredited and recognized CyberLAB (proposed 8.208(e)), and more detail on the registry display.

## Step 4. See what the recommended requirements cover

**Recommended.** Source: [National Label Profile 3.0](https://www.fcc.gov/ecfs/search/search-filings/filing/26110083758), filed by the Lead Administrator in October 2026. The FCC has not adopted it. It has said that it will seek comment on it, and on the recommendations of June 2025, in a later notice. The headings below follow that document; the counts are this list's own count of its numbered requirements.

| Part of the product | Numbered requirements | Topics |
|---|---|---|
| Non-technical controls (Section 6) | 13 | Product documentation; vulnerability management program; information dissemination; product documentation and testing enablement |
| Technical requirements for IoT products (Section 7) | 19 | Asset identification; authentication and authorization; settings and configurations; cryptography; data protection; software update; interface access control |
| Mobile application (Section 8) | 8 | IoT application identification; secure storage; secure interface access; network interface data protection |
| Cloud backend (Section 9) | 10 | Inventory and boundary; configuration baseline; identity and administrative access; transport protection; data at rest; secrets and keys; network exposure; logging and monitoring; backup and recovery; automated baseline assessment |

Two points matter for planning:

- For the mobile application and for the cloud backend, the profile offers two pathways: evidence from a named existing assessment or certification, or direct assessment by the laboratory.
- The non-technical part asks for documents and for test access. A laboratory cannot test what it cannot reach.

Preparation prompts, in this list's own words:

**Documents**

- [ ] Intended use, and a diagram of the product with all components and data flows.
- [ ] List of sensors and actuators, and of the data the product collects, stores and sends.
- [ ] A statement on whether a software and a hardware bill of materials are maintained or, if not, a description of how component vulnerabilities are tracked.
- [ ] Vulnerability management policy, evidence of vulnerability scanning, and a published vulnerability disclosure policy with a contact.
- [ ] Procedure for notifying users of security issues.
- [ ] End-of-life policy and the security support period.
- [ ] Instructions for secure disposal or reset.
- [ ] User guidance on secure setup and use.
- [ ] User documentation, and the access that the laboratory needs for testing, including test accounts.
- [ ] This list's own advice, not a requirement of the profile: also plan for firmware and application builds and for a written authorization to test the cloud environment.

**Device**

- [ ] Each product has an identifier that is unique within its ecosystem, and the ecosystem keeps an automated inventory of the connected products.
- [ ] Connections between the product's components are secured. There are no universal default passwords. Where passwords are used, they meet rules on length and content, and there is protection against brute force.
- [ ] Only authorized users can change configuration settings or restore the secure default configuration, and configuration changes reach the intended products.
- [ ] Cryptography uses algorithms, key lengths and cipher suites approved by NIST or the NSA, with TLS 1.2 or higher where TLS is used, and deprecated protocols disabled.
- [ ] Data is protected in transit and at rest. An authorized user can delete sensitive data and unlink the product, and a factory reset clears it.
- [ ] Updates are verified before installation. The product supports automatic security updates, or tells the user when an update is available.
- [ ] Interfaces are protected, and unnecessary network services are removed.

**Mobile application and cloud backend**

- [ ] Decide the pathway for each: an existing assessment or certification, or direct assessment.
- [ ] If an existing certification is used, check that its scope covers the application or the backend that the product really uses.

## Step 5. Plan for the time after certification

**Rule.**

- [ ] Keep records of the original design and of all changes that may affect compliance, of the production inspection and testing procedures, and of test results. Keep them until two years after marketing of the product has permanently ended (47 CFR 8.215).
- [ ] Be ready to investigate a complaint and report to the FCC within 20 days when the FCC requires it (47 CFR 8.214).
- [ ] The grantee is the responsible party for continued compliance (47 CFR 8.207).
- [ ] Renew the authority to use the label. The duty is in the 2024 Order (FCC 24-26, para. 122); how often is still proposed.
- [ ] Provide a product sample when the Bureau or the CLA asks for one for post-market surveillance (47 CFR 8.220(g)).

**Proposed** (DA 26-1162; may change):

- [ ] Renewal every three years, with an application at least 90 calendar days before expiry and new testing.
- [ ] Notice to the CLA of changes to the product that affect compliance.
- [ ] A named "USCTM Qualified Professional" in the company.
- [ ] A product sample for surveillance within 30 days of a request, and samples kept available after production ends.

The [comment map](da-26-1162-comment-map.md) shows what commenters said about the sample period and about which laboratory tests.

## Step 6. Start now with work that will not be wasted

Each step names its basis: a rule in force, a requirement of the recommended National Label Profile 3.0 (not adopted), or this list's own suggestion. Most of these steps also serve other markets.

1. Decide the security support period for each product, and publish it. Rule: the end date of the support period must be disclosed (47 CFR 8.208(f)).
2. Set up a vulnerability intake channel and a disclosure policy. Recommended: Section 6.2.3 of the profile.
3. Maintain a software bill of materials for firmware, application and backend. This list's suggestion. The rules ask for disclosure of whether one is maintained (47 CFR 8.222(b)(10)), and the profile asks for a declaration (Section 6.1.5).
4. Remove universal default passwords, and sign and verify software updates. Recommended: Sections 7.2.2 and 7.6.1 of the profile.
5. Give every firmware, application and backend release a version that can be read from a running product. This list's suggestion: it lets a laboratory record exactly what it tested.
6. Keep a change log that records the security impact of each change. Rule: a record of all changes that may affect compliance is already required (47 CFR 8.215(a)(1)).
7. Identify the agent for service of process in the United States. Rule: 47 CFR 8.208(i).
8. Keep the evidence already produced for other schemes, such as test reports for EN 18031 or ETSI EN 303 645. This list's suggestion. Whether the FCC will accept results from other schemes has not been decided. CTA and PTI asked for it in the comment round.

## What not to do yet

- Do not print the Mark on a product, package or web page. It may be used only after a CLA has granted authorization (47 CFR 8.209(c)).
- Do not describe a product as certified, approved or "Cyber Trust Mark ready" in a way that could mislead. The rules prohibit deceptive or misleading references to the label and the Mark in advertising (47 CFR 8.213(b)).
- Do not treat a test done before a laboratory is recognized as a certification test. No laboratory has been recognized yet, and the Lead Administrator's recommended requirements for CyberLABs say that testing done before recognition may not be presented as usable for certification.
- Do not plan a launch date around the Mark. The FCC has not announced when applications will open, and fees and test durations are not known.
