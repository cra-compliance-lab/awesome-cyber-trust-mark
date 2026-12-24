# FAQ

Part of [Awesome Cyber Trust Mark](../README.md). Traditional Chinese version: [常見問題](faq.zh-Hant.md). For what the list covers and what has changed, see the [update log](../UPDATES.md).

Short answers for manufacturers, with sources. "FCC program page" means <https://www.fcc.gov/CyberTrustMark>. Rule numbers refer to [47 CFR Part 8, Subpart B](https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-8/subpart-B). "FCC 24-26" is the 2024 Report and Order that created the program.

![How the U.S. Cyber Trust Mark program works: who sets the rules, who makes it run, and the path of a product from the manufacturer through a testing laboratory and a label administrator to the consumer.](../assets/how-it-works.png)

## The basics

### What is the U.S. Cyber Trust Mark?

It is the mark of a voluntary cybersecurity labeling program for wireless consumer IoT products, run by the U.S. Federal Communications Commission (FCC). A product that meets the program's requirements may carry a label with the Mark and a QR code. The QR code leads to information about the product's security, such as the support period and how updates are delivered. *Source: FCC program page; 47 CFR 8.203.*

### Is it mandatory?

No. The program is voluntary. A company that takes part must follow the program's rules. *Source: FCC program page.*

### Can a product get the Mark yet?

No. The FCC has not adopted the technical requirements, no testing laboratory has been recognized, and the FCC has not opened applications. The FCC says it will announce when applications can be filed. *Source: FCC program page. See [program status](program-status.md).*

### Which products are covered?

Wireless consumer IoT products. The FCC gives examples: internet-connected home security cameras, voice-activated shopping devices, smart appliances, fitness trackers, garage door openers and baby monitors. *Source: FCC program page.*

### Which products are not covered?

- Medical devices regulated by the Food and Drug Administration.
- Motor vehicles and equipment regulated by the National Highway Traffic Safety Administration.
- Wired devices.
- Products used primarily for manufacturing, industrial control or enterprise applications.
- Equipment on the FCC Covered List, and products from companies on certain national security lists or banned from federal procurement.

The FCC also states that the program does not include personal computers, smartphones and routers. *Source: FCC program page; 47 CFR 8.203(b) and 8.204. The exact wording is in [scope.md](scope.md).*

![What the program covers, what the product includes, and what is not covered.](../assets/what-is-certified.png)

### How is this different from FCC equipment authorization?

They are separate. Equipment authorization is mandatory for radio equipment and concerns radio-frequency compliance. The Cyber Trust Mark is voluntary and concerns cybersecurity. A product with an FCC ID does not have the Mark for that reason. *Source: 47 CFR Part 2, Subpart J (equipment authorization); 47 CFR Part 8, Subpart B (labeling program).*

## Who is involved

### Who tests and who certifies?

An accredited laboratory that the Lead Administrator has recognized tests the product. The 2024 Order allows three kinds: a third-party laboratory called a CyberLAB, a laboratory run by a label administrator, or the manufacturer's own in-house laboratory. A Cybersecurity Label Administrator (CLA) then reviews the application and grants or denies use of the label. The Lead Administrator, ioXt Alliance since April 2026, coordinates the CLAs, recommends requirements to the FCC and recognizes the laboratories. *Source: FCC 24-26, paras. 55, 72 and 81; 47 CFR 8.217, 8.220 and 8.221.*

### Who are the CLAs?

Twelve entities hold conditional approval, and none of them may grant the Mark yet. The names are in [program status](program-status.md). *Source: DA 24-1241; DA 26-834.*

### Is any laboratory recognized yet?

No. A laboratory first needs accreditation to ISO/IEC 17025 with the FCC program scope from a recognized accreditation body (A2LA or ANAB), and that scope depends on the technical requirements the FCC has not adopted. *Source: FCC program page; DA 26-1029.*

## Manufacturers outside the United States

### Can a manufacturer outside the United States apply?

Yes, as long as it is not otherwise prohibited from the program. *Source: FCC program page.*

### Does a foreign applicant need a presence in the United States?

Every applicant must designate an agent located in the United States for service of process. It must keep one until at least one year after marketing and importation of the product in the United States have ended, or after any FCC-related proceeding about the product has concluded, whichever is later. *Source: 47 CFR 8.208(i).*

### Does the place of manufacture matter?

The rules in force do not exclude a product because of where it is made. They exclude products made by entities on the FCC Covered List, the Department of Commerce Entity List or the Department of Defense list of Chinese military companies, by their affiliates or subsidiaries, and by entities owned or controlled by, or affiliated with, a person suspended or debarred from federal procurement. They also exclude products that contain devices or product components made by an entity on one of those three lists, or by its affiliates or subsidiaries. A further notice from 2024 on additional disclosures related to national security is still pending. *Source: 47 CFR 8.204; FCC program page.*

### Can a laboratory outside the United States become a CyberLAB?

The FCC states that entities may apply to be a recognized CyberLAB as long as they are not otherwise prohibited, and that it may set additional criteria or procedures for laboratories located outside the United States. Recognition ends if the laboratory, its affiliate or its subsidiary is owned or controlled by a foreign adversary country as defined in 15 CFR 7.4. *Source: FCC program page; 47 CFR 8.217(d).*

### Can a CLA be located outside the United States?

Not yet. The FCC says it will set qualification criteria for CLAs outside the United States once international agreements or other prerequisites are in place. *Source: FCC program page.*

## Requirements and testing

### What are the technical requirements?

They have not been adopted. They will build on NIST IR 8425. Two sets of recommendations are before the FCC: one from June 2025 and the current Lead Administrator's National Label Profile 3.0 from October 2026. The FCC has said it will seek comment on them in a later public notice. *Source: DA 26-1162, para. 6.*

### Does the test cover only the device?

No. The rules define the product as the device plus the components that are necessary to use it beyond basic operational features, such as a gateway, a companion application and a cloud backend. The recommended profile has separate parts for the IoT product, the mobile application and the cloud backend. *Source: 47 CFR 8.203(j) and (m); National Label Profile 3.0 (recommended).*

### Will test reports from other schemes be accepted, such as EN 18031 or ETSI EN 303 645?

This has not been decided. The recommended profile accepts some named certifications for the mobile application and the cloud backend. In the comment round, CTA and PTI asked the FCC to recognize existing certifications or test reports, and CTA asked it to pursue mutual recognition. The FCC says it will work with other federal agencies on international recognition of the label. *Source: FCC program page; see the [comment map](da-26-1162-comment-map.md), section 13.*

### How much will it cost, and how long will it take?

Not known. No fees or test durations have been published.

## Label and after certification

### What information will consumers see?

The registry must show, among other things: product and manufacturer name, the date and status of the authorization, the CLA and the laboratory, how to change the default password, how to configure the device securely, whether updates are automatic, the date until which security updates are promised, and whether a hardware and a software bill of materials are maintained. *Source: 47 CFR 8.222(b).*

### How long is a certification valid?

Under the rules in force, a grant stays effective until it is set aside, revoked, withdrawn, rescinded or surrendered, or until the FCC sets a termination date. The 2024 Order requires grantees to renew, and the FCC has proposed that this happen every three years. *Source: 47 CFR 8.213(a); FCC 24-26, para. 122; DA 26-1162 (proposed).*

### What happens after certification?

The grantee stays responsible for compliance and must keep design, change and test records. The 2024 Order already requires renewal, and the rules already require CLAs to carry out post-market surveillance. In October 2026 the FCC proposed the details: renewal every three years with new testing, a duty to notify the CLA of changes, and a surveillance sample of at least three percent of the products each CLA certified or renewed in the prior year. *Source: 47 CFR 8.207, 8.215 and 8.220(g); FCC 24-26, para. 122; DA 26-1162 (proposed).*

### May a company use the logo or say that a product is "ready"?

The Mark may be used only after an application has been granted, and the FCC states that the logo may not be used without its prior express written consent. The rules do not ban the word "ready", but they prohibit deceptive or misleading references to the label or the Mark in advertising. *Source: 47 CFR 8.209(c) and 8.213(b); [FCC certification mark page](https://www.fcc.gov/cybersecurity-certification-mark).*

## Following the proceeding

![Timeline of the U.S. Cyber Trust Mark: the dated steps on the record, and the five steps before the first label that have no date yet.](../assets/timeline.png)

### How can a company give its view to the FCC?

Through the FCC's Electronic Comment Filing System, in PS Docket No. 23-239. Deadlines for the label, renewal and surveillance proposals: comments 2026-12-23, reply comments 2027-01-07. Filing is free and does not need an account. Everything filed is public. *Source: DA 26-1265; [ECFS filing form](https://www.fcc.gov/ecfs/filings/standard).*

### Where can changes be followed?

On the FCC program page, in the docket, and in this repository's [status table](../README.md#where-the-program-stands) and [update log](../UPDATES.md).
