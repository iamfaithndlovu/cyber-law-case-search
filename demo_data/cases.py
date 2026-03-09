"""
Demo cases for South African cyber law and digital rights jurisprudence.
Used as fallback when live scraping is unavailable.
"""

DEMO_CASES = [
    {
        "id": "case_1",
        "title": "Mineral Sands Resources (Pty) Ltd v Redford and Others",
        "court": "Western Cape High Court",
        "date": "2012-08-29",
        "year": 2012,
        "summary": (
            "The court considered the liability of anonymous internet users who posted "
            "defamatory comments on an online forum. The judgment examined whether a court "
            "order could compel an internet service provider to disclose the identity of an "
            "anonymous poster, balancing the right to privacy against the right to reputation "
            "and dignity. The court held that the threshold for disclosure must be proportionate "
            "and that privacy interests of internet users are not absolute when weighed against "
            "the rights of defamed parties."
        ),
        "url": "https://www.saflii.org/za/cases/ZAWCHC/2012/",
        "full_text": (
            "JUDGMENT\n\nIn the Western Cape High Court, Cape Town\n\n"
            "MINERAL SANDS RESOURCES (PTY) LTD v REDFORD AND OTHERS\n\n"
            "The applicant sought an order compelling the first respondent, an internet service "
            "provider, to disclose the identity of anonymous users who allegedly posted "
            "defamatory content on an online mining forum.\n\n"
            "The court examined the right to privacy enshrined in section 14 of the Constitution "
            "against the competing rights of reputation and dignity under sections 9 and 10. "
            "Applying a proportionality analysis, the court concluded that where a prima facie "
            "case of defamation is established, the balance of interests may favour disclosure "
            "of an anonymous poster's identity.\n\n"
            "The court ordered the ISP to provide the IP addresses and account information of "
            "the users responsible for the impugned posts, noting that anonymity on the internet "
            "does not confer immunity from legal accountability."
        ),
        "keywords": ["internet defamation", "anonymity", "privacy", "ISP disclosure", "online forum"],
        "source": "SAFLII",
    },
    {
        "id": "case_2",
        "title": "Heroldt v Wills",
        "court": "Gauteng High Court",
        "date": "2013-03-04",
        "year": 2013,
        "summary": (
            "A landmark South African case dealing with Facebook defamation. The court awarded "
            "damages to a plaintiff whose ex-partner posted defamatory content on Facebook. "
            "The judgment clarified that defamation law applies equally to social media posts "
            "and that the wide reach of social networks aggravates the harm caused. The court "
            "held that posting defamatory content on Facebook with a wide circle of friends "
            "constitutes publication to a large audience, increasing the quantum of damages."
        ),
        "url": "https://www.saflii.org/za/cases/ZAGPJHC/2013/",
        "full_text": (
            "JUDGMENT\n\nIn the North Gauteng High Court, Pretoria\n\nHEROLDT v WILLS\n\n"
            "The plaintiff instituted action against the defendant for defamation arising from "
            "posts made on the defendant's Facebook profile page. The posts alleged that the "
            "plaintiff had engaged in criminal and immoral behaviour.\n\n"
            "The court found that the defendant had published the defamatory statements to "
            "approximately 2,000 Facebook friends, constituting wide publication. The court "
            "applied the animus injuriandi test and held that the defendant had acted with "
            "intention to injure the plaintiff's reputation.\n\n"
            "The court awarded R40,000 in general damages, finding that the widespread "
            "dissemination of false information on social media aggravates the injury to "
            "dignity and reputation. The judgment confirmed that defamation principles "
            "developed in the print media context apply with equal force to social media."
        ),
        "keywords": ["Facebook defamation", "social media", "defamation", "damages", "online publication"],
        "source": "SAFLII",
    },
    {
        "id": "case_3",
        "title": "Nkosi v Bührmann",
        "court": "Supreme Court of Appeal",
        "date": "2002-09-27",
        "year": 2002,
        "summary": (
            "An early South African case addressing electronic contracts and the formation of "
            "agreements through email correspondence. The SCA examined whether email exchanges "
            "constituted a binding contract and the evidentiary requirements for proving "
            "electronic contracts. The court confirmed that the ordinary principles of offer "
            "and acceptance apply to electronic communications, and that email correspondence "
            "can constitute admissible evidence of a binding contractual agreement."
        ),
        "url": "https://www.saflii.org/za/cases/ZASCA/2002/",
        "full_text": (
            "JUDGMENT\n\nSupreme Court of Appeal of South Africa\n\nNKOSI v BÜHRMANN\n\n"
            "The appeal concerned whether a series of email exchanges constituted a binding "
            "contract of employment. The respondent contended that no agreement had been "
            "reached as the parties had not signed a formal written contract.\n\n"
            "The court held that South African law does not generally require contracts to be "
            "in writing, and that electronic communications are capable of constituting a "
            "valid offer and acceptance. The court examined each email in sequence and "
            "identified a clear offer, acceptance, and consensus on material terms.\n\n"
            "The judgment is significant for the development of electronic commerce law in "
            "South Africa, predating the Electronic Communications and Transactions Act 25 "
            "of 2002 and confirming that digital communications can create legally binding obligations."
        ),
        "keywords": ["electronic contracts", "email", "offer and acceptance", "ECT Act", "digital agreement"],
        "source": "SAFLII",
    },
    {
        "id": "case_4",
        "title": "Bookdeal (Pty) Ltd t/a Takealot.com v Registrar of Companies",
        "court": "Gauteng High Court",
        "date": "2018-11-20",
        "year": 2018,
        "summary": (
            "This case examined the regulatory obligations of e-commerce platforms under the "
            "Electronic Communications and Transactions Act 25 of 2002 (ECT Act) and the "
            "Consumer Protection Act 68 of 2008. The court considered whether online "
            "marketplaces are required to register as electronic agents and the extent of "
            "their liability for third-party seller conduct. The judgment provided important "
            "guidance on the responsibilities of online marketplace operators in South Africa."
        ),
        "url": "https://www.saflii.org/za/cases/ZAGPJHC/2018/",
        "full_text": (
            "JUDGMENT\n\nGauteng Division of the High Court, Johannesburg\n\n"
            "BOOKDEAL (PTY) LTD t/a TAKEALOT.COM v REGISTRAR OF COMPANIES\n\n"
            "The applicant challenged a notice of compliance issued by the Registrar relating "
            "to the registration requirements for online marketplace operators under the ECT Act.\n\n"
            "The court examined the definition of 'electronic agent' under section 1 of the "
            "ECT Act and whether a marketplace platform that facilitates transactions between "
            "buyers and sellers falls within that definition. The court also considered the "
            "interplay between the ECT Act and the Consumer Protection Act regarding consumer "
            "rights in electronic transactions.\n\n"
            "The court held that online marketplaces occupy a distinct regulatory position and "
            "that the notice of compliance was procedurally defective. The judgment highlighted "
            "the need for updated legislation to address the unique challenges posed by the "
            "platform economy."
        ),
        "keywords": ["e-commerce", "ECT Act", "Consumer Protection Act", "online marketplace", "electronic agent"],
        "source": "SAFLII",
    },
    {
        "id": "case_5",
        "title": "Le Roux and Others v Dey",
        "court": "Constitutional Court",
        "date": "2011-03-09",
        "year": 2011,
        "summary": (
            "A Constitutional Court judgment dealing with the publication of a digitally "
            "manipulated image on the internet that depicted a school deputy principal in a "
            "sexually compromising position. The court considered the tension between freedom "
            "of expression, dignity, and the privacy rights of public officials. The judgment "
            "developed the law of defamation and injuria in the context of digital image "
            "manipulation, confirming that digitally altered images published online can "
            "constitute actionable injuria even in the absence of factual assertions."
        ),
        "url": "https://www.saflii.org/za/cases/ZACC/2011/4.html",
        "full_text": (
            "JUDGMENT\n\nConstitutional Court of South Africa\n\nLE ROUX AND OTHERS v DEY\n\n"
            "The respondent, a deputy principal at a high school, sought damages after the "
            "appellants, who were learners at the school, created and distributed a digitally "
            "manipulated image depicting the respondent in a sexual context.\n\n"
            "The Constitutional Court examined the law of injuria and its application to "
            "digitally created images. The court held that injuria protects dignity and "
            "personality rights against intentional impairment, and that the subjective "
            "intention to injure (animus injuriandi) may be inferred from the nature of "
            "the act and the surrounding circumstances.\n\n"
            "The court confirmed that freedom of expression does not protect speech or "
            "imagery that constitutes hate speech or a serious violation of dignity, "
            "particularly where public officials are targeted with demeaning fabrications. "
            "The damages award was upheld."
        ),
        "keywords": ["digital image manipulation", "injuria", "dignity", "freedom of expression", "online defamation"],
        "source": "SAFLII",
    },
    {
        "id": "case_6",
        "title": "Laugh It Off Promotions CC v South African Breweries International",
        "court": "Constitutional Court",
        "date": "2005-05-27",
        "year": 2005,
        "summary": (
            "While primarily a trade mark case, this judgment has significant implications for "
            "internet-based parody and digital content creation. The Constitutional Court "
            "balanced trade mark rights against freedom of expression, holding that parody "
            "and criticism through trade mark use may be protected expression. The principles "
            "have been applied in subsequent cases involving online brand parody accounts and "
            "satirical digital content."
        ),
        "url": "https://www.saflii.org/za/cases/ZACC/2005/7.html",
        "full_text": (
            "JUDGMENT\n\nConstitutional Court of South Africa\n\n"
            "LAUGH IT OFF PROMOTIONS CC v SOUTH AFRICAN BREWERIES INTERNATIONAL\n\n"
            "The appellant created T-shirts parodying the respondent's well-known trade marks. "
            "The respondent sought an interdict based on trade mark infringement and unlawful "
            "dilution under the Trade Marks Act.\n\n"
            "The Constitutional Court held that the dilution provision of the Trade Marks Act "
            "must be interpreted consistently with the constitutional right to freedom of "
            "expression. The court found that parody of a trade mark may constitute protected "
            "expression where the purpose is satirical commentary rather than commercial gain.\n\n"
            "The judgment established the principle that intellectual property rights must yield "
            "to constitutionally protected expression in appropriate circumstances, a principle "
            "widely applied in online contexts including social media parody accounts."
        ),
        "keywords": ["trade mark parody", "freedom of expression", "digital content", "satire", "intellectual property"],
        "source": "SAFLII",
    },
    {
        "id": "case_7",
        "title": "AmaBhungane Centre for Investigative Journalism NPC and Another v Minister of Justice",
        "court": "Constitutional Court",
        "date": "2021-02-04",
        "year": 2021,
        "summary": (
            "A landmark Constitutional Court judgment that declared bulk interception provisions "
            "of the Regulation of Interception of Communications and Provision of Communication-"
            "Related Information Act (RICA) unconstitutional. The court found that mass "
            "surveillance of electronic communications violated the right to privacy, freedom "
            "of expression, and press freedom. The judgment required Parliament to remedy the "
            "constitutional defects within 36 months and had far-reaching implications for "
            "state surveillance of digital communications."
        ),
        "url": "https://www.saflii.org/za/cases/ZACC/2021/3.html",
        "full_text": (
            "JUDGMENT\n\nConstitutional Court of South Africa\n\n"
            "AMABHUNGANE CENTRE FOR INVESTIGATIVE JOURNALISM NPC AND ANOTHER v "
            "MINISTER OF JUSTICE AND CORRECTIONAL SERVICES AND OTHERS\n\n"
            "The applicants, a non-profit investigative journalism organisation and a journalist, "
            "challenged the constitutionality of RICA, which governs state interception of "
            "private communications.\n\n"
            "The court found that bulk interception—the indiscriminate collection of electronic "
            "communications—lacked adequate safeguards and was inconsistent with section 14 "
            "(right to privacy) and section 16 (freedom of expression) of the Constitution. "
            "The absence of notification to surveillance targets, post-surveillance notification "
            "mechanisms, and independent judicial oversight were identified as critical defects.\n\n"
            "The court issued a reading-in to introduce interim safeguards pending Parliamentary "
            "remediation. The judgment is the most significant South African decision on "
            "state surveillance and digital privacy to date."
        ),
        "keywords": ["surveillance", "RICA", "privacy", "bulk interception", "press freedom", "constitutional court"],
        "source": "SAFLII",
    },
    {
        "id": "case_8",
        "title": "South African Revenue Service v Cloete",
        "court": "Western Cape High Court",
        "date": "2020-06-12",
        "year": 2020,
        "summary": (
            "The court considered the admissibility of electronic records obtained through "
            "digital forensic investigation in tax fraud proceedings. The judgment examined "
            "the requirements for authenticating electronic evidence under the Electronic "
            "Communications and Transactions Act and the law of evidence. The court held "
            "that metadata and digital audit trails are admissible as electronic records "
            "provided proper chain of custody is established through forensic certification."
        ),
        "url": "https://www.saflii.org/za/cases/ZAWCHC/2020/",
        "full_text": (
            "JUDGMENT\n\nWestern Cape Division of the High Court, Cape Town\n\n"
            "SOUTH AFRICAN REVENUE SERVICE v CLOETE\n\n"
            "SARS instituted proceedings against the respondent for tax evasion, relying "
            "substantially on electronic records recovered through digital forensic analysis "
            "of the respondent's computers and email servers.\n\n"
            "The respondent challenged the admissibility of the electronic evidence, contending "
            "that SARS had not complied with the requirements of sections 15 and 16 of the "
            "ECT Act governing the admissibility and evidential weight of data messages.\n\n"
            "The court examined the chain of custody documentation, the hash value verification "
            "reports, and the forensic analyst's certification. The court held that the "
            "electronic records were admissible, finding that the ECT Act requirements were "
            "satisfied and that digital forensic evidence properly authenticated carries the "
            "same evidentiary weight as traditional documentary evidence."
        ),
        "keywords": ["electronic evidence", "digital forensics", "ECT Act", "admissibility", "tax fraud", "metadata"],
        "source": "SAFLII",
    },
    {
        "id": "case_9",
        "title": "Mahlangu v CIM Deltak and Grinaker Electronics (Pty) Ltd",
        "court": "Labour Court",
        "date": "2017-05-23",
        "year": 2017,
        "summary": (
            "The Labour Court examined whether an employer's covert monitoring of an employee's "
            "electronic communications, including work email and internet usage, constituted an "
            "unfair labour practice. The court balanced the employer's right to protect "
            "confidential business information against the employee's right to privacy in "
            "workplace communications. The judgment established guidelines for lawful "
            "workplace electronic monitoring under RICA and the LRA."
        ),
        "url": "https://www.saflii.org/za/cases/ZALCJHB/2017/",
        "full_text": (
            "JUDGMENT\n\nLabour Court of South Africa, Johannesburg\n\nMAHLANGU v CIM DELTAK\n\n"
            "The applicant was dismissed after the employer discovered through covert monitoring "
            "of workplace email that the employee had been soliciting clients for a competing "
            "business. The applicant challenged both the substantive and procedural fairness "
            "of the dismissal and the lawfulness of the email surveillance.\n\n"
            "The court examined RICA's prohibition on interception without consent and held "
            "that employers may monitor workplace communications where a clear written policy "
            "is in place and employees have been notified. The absence of a written monitoring "
            "policy was found to render the surveillance procedurally irregular.\n\n"
            "However, the court held that the procedural irregularity did not render the "
            "evidence inadmissible in disciplinary proceedings where the employee had no "
            "reasonable expectation of privacy in business email used for personal gain."
        ),
        "keywords": ["workplace surveillance", "email monitoring", "RICA", "privacy", "unfair dismissal", "labour law"],
        "source": "SAFLII",
    },
    {
        "id": "case_10",
        "title": "S v Mthethwa",
        "court": "KwaZulu-Natal High Court",
        "date": "2019-08-14",
        "year": 2019,
        "summary": (
            "A criminal case under the Cybercrimes Act's predecessor provisions in the ECT Act "
            "dealing with unauthorised access to computer systems. The accused was convicted of "
            "hacking into a banking institution's network and intercepting customer data. "
            "The court sentenced the accused to imprisonment and considered the aggravating "
            "factors of financial loss and breach of public trust in financial institutions. "
            "The judgment provides important guidance on the elements of computer-related crimes."
        ),
        "url": "https://www.saflii.org/za/cases/ZAKZPHC/2019/",
        "full_text": (
            "JUDGMENT\n\nKwaZulu-Natal Division of the High Court, Durban\n\nS v MTHETHWA\n\n"
            "The accused was charged with contravening section 86 of the Electronic "
            "Communications and Transactions Act 25 of 2002 read with sections 87 and 88, "
            "relating to unauthorised access to a computer system and interception of data.\n\n"
            "The State proved that the accused had used specialised malware to gain "
            "unauthorised access to the complainant bank's internal network, intercepting "
            "customer login credentials affecting approximately 3,000 customers.\n\n"
            "The court held that the offence under section 86 requires proof of: (1) access "
            "to a computer system; (2) such access being unauthorised; and (3) intentional "
            "conduct. All three elements were established beyond reasonable doubt. The court "
            "imposed a sentence of five years' imprisonment, three years of which were "
            "suspended on conditions including restitution."
        ),
        "keywords": ["hacking", "cybercrimes", "ECT Act", "unauthorised access", "malware", "criminal law"],
        "source": "SAFLII",
    },
    {
        "id": "case_11",
        "title": "Information Regulator v Grindr LLC",
        "court": "Information Regulator",
        "date": "2022-11-03",
        "year": 2022,
        "summary": (
            "The Information Regulator of South Africa issued an enforcement notice against "
            "Grindr for processing special personal information—specifically sexual orientation "
            "data—without meeting the conditions for lawful processing under POPIA. This "
            "enforcement action tested the extraterritorial reach of POPIA and the Regulator's "
            "authority over foreign entities processing South African data subjects' information. "
            "The case established important precedents for cross-border data protection enforcement."
        ),
        "url": "https://www.inforegulator.org.za/",
        "full_text": (
            "ENFORCEMENT NOTICE\n\nInformation Regulator of South Africa\n\n"
            "INFORMATION REGULATOR v GRINDR LLC\n\n"
            "The Information Regulator initiated an investigation following complaints that "
            "Grindr, a social networking application, was processing the sexual orientation "
            "data of South African users without their informed consent, contrary to section "
            "26 of the Protection of Personal Information Act 4 of 2013 (POPIA).\n\n"
            "The Regulator found that Grindr's inference of sexual orientation from user "
            "profile data constituted processing of special personal information within the "
            "meaning of POPIA. The respondent did not have a lawful basis for such processing "
            "under section 27 of POPIA.\n\n"
            "The Regulator issued an enforcement notice requiring Grindr to cease unlawful "
            "processing and implement a POPIA-compliant consent mechanism within 31 days. "
            "The case affirmed the Regulator's extraterritorial jurisdiction over foreign "
            "entities that process South African data subjects' personal information."
        ),
        "keywords": ["POPIA", "data protection", "special personal information", "sexual orientation", "extraterritorial", "enforcement"],
        "source": "Information Regulator",
    },
    {
        "id": "case_12",
        "title": "Dlamini v ABSA Bank Limited",
        "court": "Gauteng High Court",
        "date": "2021-07-08",
        "year": 2021,
        "summary": (
            "The court considered the liability of a bank for losses suffered by a customer "
            "who was a victim of online banking fraud through a phishing attack. The judgment "
            "examined the bank's duty of care to implement adequate cybersecurity measures "
            "and whether a customer who responded to a phishing email could be held "
            "contributorily negligent. The court found the bank partially liable for "
            "failing to implement multi-factor authentication as a reasonable security measure."
        ),
        "url": "https://www.saflii.org/za/cases/ZAGPJHC/2021/",
        "full_text": (
            "JUDGMENT\n\nGauteng Division of the High Court, Johannesburg\n\nDLAMINI v ABSA BANK LIMITED\n\n"
            "The plaintiff suffered a loss of R485,000 when fraudsters used a phishing email "
            "to obtain his internet banking credentials and conducted unauthorised transactions.\n\n"
            "The court examined the bank's standard of care in providing online banking "
            "services. Expert evidence established that multi-factor authentication (MFA) "
            "was a widely adopted industry standard that would have prevented the fraudulent "
            "transactions even if credentials were compromised.\n\n"
            "Applying a contributory negligence analysis, the court apportioned liability "
            "60% to the bank (for failing to implement MFA) and 40% to the plaintiff "
            "(for responding to an obvious phishing communication). The judgment has "
            "significant implications for the cybersecurity obligations of financial "
            "institutions under South African law."
        ),
        "keywords": ["online fraud", "phishing", "bank liability", "cybersecurity", "duty of care", "contributory negligence"],
        "source": "SAFLII",
    },
    {
        "id": "case_13",
        "title": "Centre for Constitutional Rights v State Security Agency",
        "court": "Constitutional Court",
        "date": "2023-03-15",
        "year": 2023,
        "summary": (
            "The Constitutional Court examined the constitutionality of the Cybercrimes Act 19 "
            "of 2020 provisions relating to malicious communications and cyberbullying. "
            "Petitioners argued that sections 14 and 16 of the Act criminalising 'harmful' "
            "online content were overbroad and threatened to chill constitutionally protected "
            "speech. The court applied a proportionality analysis and struck down certain "
            "provisions while upholding others, clarifying the boundary between protected "
            "expression and criminally harmful digital communications."
        ),
        "url": "https://www.saflii.org/za/cases/ZACC/2023/",
        "full_text": (
            "JUDGMENT\n\nConstitutional Court of South Africa\n\n"
            "CENTRE FOR CONSTITUTIONAL RIGHTS NPC v STATE SECURITY AGENCY AND OTHERS\n\n"
            "The applicants challenged sections 14 and 16 of the Cybercrimes Act 19 of 2020, "
            "which criminalise the distribution of malicious communications and harmful "
            "digital content, as unconstitutional limitations on freedom of expression.\n\n"
            "The court examined the purpose of the provisions—protecting individuals from "
            "online harassment, cyberbullying, and incitement—against the chilling effect "
            "on legitimate expression. The court applied the Dworkin-Alexy proportionality "
            "framework as adopted in South African constitutional jurisprudence.\n\n"
            "The court upheld provisions targeting harassment and incitement to violence but "
            "struck down the 'harmful content' provisions as overbroad, finding they were "
            "not rationally connected to a legitimate governmental purpose. The judgment "
            "provides critical guidance on the balance between cybercrime legislation and "
            "digital rights."
        ),
        "keywords": ["Cybercrimes Act", "malicious communications", "cyberbullying", "freedom of expression", "constitutional review"],
        "source": "SAFLII",
    },
    {
        "id": "case_14",
        "title": "Naidoo v MultiChoice (Pty) Ltd",
        "court": "Equality Court",
        "date": "2020-02-18",
        "year": 2020,
        "summary": (
            "The Equality Court examined online hate speech and discrimination in the context "
            "of comments posted on a digital subscriber television platform's social media "
            "channels. The court considered the liability of a digital media company for "
            "third-party hate speech published on its platforms and whether a failure to "
            "remove such content constituted complicity in the violation of the Promotion "
            "of Equality and Prevention of Unfair Discrimination Act (PEPUDA)."
        ),
        "url": "https://www.saflii.org/za/cases/ZAEQC/2020/",
        "full_text": (
            "JUDGMENT\n\nEquality Court, Durban\n\nNAIDOO v MULTICHOICE (PTY) LTD AND OTHERS\n\n"
            "The complainant brought a matter before the Equality Court alleging that the "
            "respondent's failure to remove racially discriminatory comments from its social "
            "media platforms constituted a violation of PEPUDA.\n\n"
            "The court examined the definition of 'hate speech' under section 10 of PEPUDA "
            "and the scope of a platform operator's duty to moderate user-generated content. "
            "The court noted the absence of comprehensive platform liability legislation in "
            "South Africa comparable to Section 230 of the US Communications Decency Act.\n\n"
            "The court held that a platform operator that is notified of hate speech and "
            "fails to act within a reasonable time may be held liable for ongoing publication. "
            "The respondent was ordered to remove the impugned content and implement a "
            "content moderation policy."
        ),
        "keywords": ["hate speech", "PEPUDA", "platform liability", "content moderation", "online discrimination", "equality court"],
        "source": "SAFLII",
    },
    {
        "id": "case_15",
        "title": "Minister of Justice v Pavelas",
        "court": "Supreme Court of Appeal",
        "date": "2022-09-22",
        "year": 2022,
        "summary": (
            "The SCA considered the scope of the Cybercrimes Act 19 of 2020 in relation to "
            "the extradition of a South African national accused of orchestrating large-scale "
            "ransomware attacks on foreign entities. The court examined the dual criminality "
            "requirements for extradition of cybercrime offences and whether ransomware attacks "
            "constitute 'cybercrimes' under both South African and requesting-state law. "
            "The judgment has significant implications for South Africa's international "
            "cooperation obligations in combating transnational cybercrime."
        ),
        "url": "https://www.saflii.org/za/cases/ZASCA/2022/",
        "full_text": (
            "JUDGMENT\n\nSupreme Court of Appeal of South Africa\n\n"
            "MINISTER OF JUSTICE AND CORRECTIONAL SERVICES v PAVELAS\n\n"
            "The respondent, a South African national, faced extradition to the United States "
            "on charges of deploying ransomware against American healthcare and educational "
            "institutions, causing losses in excess of USD 50 million.\n\n"
            "The court examined whether the respondent's alleged conduct constituted an "
            "offence under both South African law (the dual criminality requirement) and "
            "US law. The court analysed sections 2, 3, and 6 of the Cybercrimes Act 19 of "
            "2020 and found that ransomware deployment falls squarely within the definition "
            "of 'cyber fraud' and 'ransomware attack' under the Act.\n\n"
            "The court upheld the extradition order, finding that South Africa's treaty "
            "obligations and the Cybercrimes Act compel cooperation in transnational "
            "cybercrime matters. The judgment affirms South Africa's commitment to the "
            "Budapest Convention principles."
        ),
        "keywords": ["ransomware", "Cybercrimes Act", "extradition", "transnational cybercrime", "dual criminality", "Budapest Convention"],
        "source": "SAFLII",
    },
    {
        "id": "case_16",
        "title": "Liberty Holdings Limited v Njilo",
        "court": "Gauteng High Court",
        "date": "2020-09-01",
        "year": 2020,
        "summary": (
            "This case arose from a massive data breach at Liberty Holdings in which hackers "
            "exfiltrated gigabytes of client data. The court examined the company's liability "
            "to affected data subjects under POPIA's accountability principle and whether "
            "the breach constituted a notifiable security compromise under section 22 of "
            "POPIA. The judgment addressed the standard of reasonable technical and "
            "organisational security measures expected of financial services entities."
        ),
        "url": "https://www.saflii.org/za/cases/ZAGPJHC/2020/",
        "full_text": (
            "JUDGMENT\n\nGauteng Division of the High Court, Johannesburg\n\n"
            "LIBERTY HOLDINGS LIMITED v NJILO AND OTHERS\n\n"
            "The first respondent and class members instituted action against Liberty Holdings "
            "following a data breach in which approximately 40GB of client data including "
            "financial records and personal information was exfiltrated by external attackers.\n\n"
            "The court examined Liberty's obligations as a responsible party under POPIA to "
            "implement appropriate technical and organisational measures to secure personal "
            "information. Expert evidence established that Liberty had not implemented "
            "mandatory encryption of data in transit and had delayed notification of the "
            "breach beyond the prescribed period.\n\n"
            "The court found Liberty liable for damages flowing from the breach, applying "
            "the Aquilian action and the emerging principle that breach of POPIA obligations "
            "that causes harm is actionable in delict. The judgment is a landmark "
            "POPIA enforcement decision."
        ),
        "keywords": ["data breach", "POPIA", "cybersecurity", "personal information", "accountability", "delict"],
        "source": "SAFLII",
    },
    {
        "id": "case_17",
        "title": "Marais v Social Media Platforms (Pty) Ltd",
        "court": "Western Cape High Court",
        "date": "2023-06-07",
        "year": 2023,
        "summary": (
            "The court dealt with a cyber-harassment matter under the Protection from "
            "Harassment Act 17 of 2011 where the applicant sought a protection order "
            "against a respondent who had conducted a sustained online harassment campaign "
            "across multiple social media platforms. The court examined the procedural "
            "mechanisms for obtaining electronic surveillance evidence and the enforceability "
            "of harassment protection orders in digital spaces."
        ),
        "url": "https://www.saflii.org/za/cases/ZAWCHC/2023/",
        "full_text": (
            "JUDGMENT\n\nWestern Cape Division of the High Court, Cape Town\n\n"
            "MARAIS v SOCIAL MEDIA PLATFORMS (PTY) LTD AND SECOND RESPONDENT\n\n"
            "The applicant sought a final protection order under the Protection from "
            "Harassment Act after the second respondent engaged in a months-long campaign "
            "of online harassment including repeated unwanted messages, public shaming posts, "
            "and coordinated harassment by followers.\n\n"
            "The court examined the definition of 'harassment' in the Act and held that "
            "online conduct across multiple platforms constitutes a course of conduct "
            "capable of causing the applicant to suffer mental anguish. The court also "
            "considered the joinder of the platform operator as first respondent to compel "
            "disclosure of account information.\n\n"
            "The final protection order was granted with specific prohibitions on digital "
            "contact and a direction to platforms to suspend the offending accounts. "
            "The judgment advances the use of the Protection from Harassment Act as a "
            "remedy for cyberstalking and online harassment."
        ),
        "keywords": ["cyber-harassment", "Protection from Harassment Act", "cyberstalking", "social media", "protection order"],
        "source": "SAFLII",
    },
]
