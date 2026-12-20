"""Global Scholars Desk catalogue (approved by the owner on 20 Dec 2026): 7 sections x 20 subjects, common to students in any country.
Each entry: name | one-line blurb | what it covers (semicolon-separated)."""
SECTIONS = [
 ("Common core", "🧭", "#22d3ee", "Feb 2027 (expected by 1 Feb)", """
Academic English and Essay Writing|Write clear, well-argued essays and reports in academic English.|Paragraph and essay structure; argument and evidence; academic style and vocabulary; editing and proofreading
Critical Thinking|Judge arguments and evidence instead of accepting claims at face value.|Arguments and fallacies; evaluating sources; bias and assumptions; reasoning to a conclusion
Research Methods and Referencing|Plan a small research project and cite sources correctly.|Research questions; qualitative and quantitative methods; finding and judging sources; APA, MLA and Harvard referencing
Study Skills and Exam Techniques|Learn faster and perform better in any exam system.|Active recall and spaced repetition; note-making; time in the exam hall; handling exam stress
Statistics for Everyone|Read graphs, averages and probabilities without fear.|Mean, median and spread; charts and tables; probability basics; misleading statistics
Digital Literacy and AI Basics|Use computers, the internet and AI tools wisely and safely.|Online safety and privacy; searching and judging information; how AI tools work; using AI honestly in study
Public Speaking and Presentations|Speak with confidence in class, at work and on stage.|Structuring a talk; voice and body language; slides that help; handling questions
Personal Finance and Money Skills|Manage money: budgeting, saving, borrowing and investing basics.|Budgets and saving; interest and debt; banking and digital payments; basics of investing and risk
Ethics and Global Citizenship|Think about right and wrong in a connected world.|Major ethical ideas; human rights and responsibilities; global challenges; acting as a global citizen
Career Planning and CV Writing|Choose a direction and present yourself well to employers and universities.|Finding strengths and interests; CVs and cover letters; interviews; professional online profiles
Mathematics for Everyday Life|The practical maths every adult uses.|Percentages and ratios; units and estimation; simple equations; reading data
Introduction to Economics|How markets, prices, jobs and governments shape everyday life.|Scarcity and choice; supply and demand; inflation and unemployment; role of government
Introduction to Computer Programming|Write your first programs and think like a programmer.|Variables and data types; conditions and loops; functions; solving problems step by step
Data Literacy and Spreadsheets|Organise, analyse and chart data in a spreadsheet.|Tables and formulas; sorting and filtering; charts; drawing honest conclusions
Environmental Sustainability|Climate, resources and how to live and work sustainably.|Climate change basics; energy and resources; biodiversity; sustainable choices and policy
Time Management and Productivity|Plan your days and finish what matters.|Priorities and planning; focus and distraction; habits; balancing study, work and rest
Leadership and Teamwork|Work well in teams and lead small groups.|Team roles; communication and trust; resolving conflict; leading by example
Intercultural Communication|Communicate respectfully across cultures and languages.|Culture and values; verbal and non-verbal differences; avoiding stereotypes; working in global teams
Logic and Reasoning|Train clear thinking with patterns, deduction and puzzles.|Deductive and inductive reasoning; logical statements; puzzles and patterns; decision making
Wellbeing and Mental Fitness|Habits that keep the mind and body healthy while studying.|Sleep, exercise and food basics; stress and resilience; focus and rest; when and where to get help
"""),
 ("Medicine", "🩺", "#2dd4bf", "Feb 2027 (expected by 4 Feb)", """
Human Anatomy|The structure of the human body, region by region.|Body planes and terms; bones, joints and muscles; organs and systems; clinically important anatomy
Human Physiology|How the body works, from cells to systems.|Cell physiology; blood and circulation; respiration and kidneys; nerves, muscles and hormones
Medical Biochemistry|The chemistry of life and of disease.|Carbohydrate, lipid and protein metabolism; enzymes; vitamins and minerals; clinical biochemistry
Histology and Embryology|Tissues under the microscope and how the body develops.|Epithelium, connective tissue, muscle and nerve; organ histology; early development; congenital anomalies
Pathology|How and why disease happens in cells, tissues and organs.|Cell injury and inflammation; healing; neoplasia; systemic pathology
Pharmacology (concepts)|How medicines act on the body, in principle (no doses).|Pharmacokinetics and pharmacodynamics; drug classes and mechanisms; adverse effects; rational use of medicines
Microbiology and Immunology|Microbes that cause disease and how the body defends itself.|Bacteria, viruses, fungi and parasites; immunity; infection control; vaccines
Medical Genetics|Genes, inheritance and genetic disease.|DNA and chromosomes; patterns of inheritance; common genetic disorders; genetic testing and ethics
Public Health and Epidemiology|Health of populations: measuring, preventing and controlling disease.|Measures of disease; study designs; screening and prevention; health systems
Forensic Medicine|Medicine and the law: injuries, death and medical evidence.|Death and post-mortem changes; injuries; medical records and consent; medico-legal duties
Internal Medicine (concepts)|Core adult diseases explained by system.|Cardiovascular and respiratory disease; diabetes and endocrine; kidney and liver; infectious disease
Surgery (concepts)|Principles of surgical disease and care.|Wounds and healing; trauma basics; common surgical conditions; care before and after surgery
Paediatrics (concepts)|Child health from birth to adolescence.|Growth and development; newborn care; common childhood illnesses; immunisation
Obstetrics and Gynaecology (concepts)|Pregnancy, birth and women's health.|Normal pregnancy and antenatal care; labour; common gynaecological conditions; reproductive health
Psychiatry and Mental Health (concepts)|Understanding common mental disorders and care.|Assessment and history; mood and anxiety disorders; psychosis; stigma and support
Emergency Medicine and First Aid|What to do first in an emergency.|Basic life support concepts; airway, breathing, circulation; common emergencies; triage
Radiology and Medical Imaging|How X-ray, ultrasound, CT and MRI show the body.|Imaging methods and safety; reading basic X-rays; when each scan is used; common findings
Global Health and Tropical Diseases|Health problems across the world and how they are tackled.|Malaria, TB, HIV and neglected diseases; nutrition and water; global health bodies; health equity
Clinical Skills and Patient Communication|Talking to, examining and caring for patients.|History taking; general examination; explaining and consent; breaking bad news
Medical Ethics and Professionalism|Doing the right thing as a doctor.|Autonomy, beneficence, justice; confidentiality and consent; errors and honesty; professional conduct
"""),
 ("Humanities", "🏛️", "#a78bfa", "Feb 2027 (expected by 7 Feb)", """
Ancient Civilisations|Mesopotamia, Egypt, the Indus, China, Greece and Rome.|Early cities and writing; empires and religions; science and art; legacy today
Modern World History|From the French Revolution to today.|Revolutions and nations; empires and decolonisation; world wars and the Cold War; globalisation
Introduction to Philosophy|The big questions of knowledge, reality and how to live.|Plato to Kant; knowledge and belief; mind and reality; ethics
Introduction to Psychology|How people think, feel and behave.|Brain and behaviour; learning and memory; development; personality and mental health
Introduction to Sociology|How societies work and change.|Culture and socialisation; class, gender and race; institutions; social change
Anthropology|Human beings across time and cultures.|Human evolution; kinship and family; religion and ritual; fieldwork methods
Political Theory|Ideas of power, justice, liberty and democracy.|State and sovereignty; liberty and equality; justice; democracy and its critics
Global Politics and International Relations|How states and international bodies interact.|Realism, liberalism and constructivism; war and peace; international organisations; global governance
Linguistics|The science of language.|Sounds and words; grammar; meaning; language change and society
World Literature|Great writing from every continent.|Epics and classics; the novel; poetry and drama; reading critically
Religious Studies|The world's religions, studied respectfully and objectively.|Major traditions; texts and practices; religion and society; religious freedom
Gender Studies|How ideas about gender shape lives and societies.|Sex and gender; feminism and its waves; gender and work; rights and policy
Media and Communication Studies|News, entertainment and social media in society.|Media theories; journalism; advertising; social media and misinformation
Economics for Humanities|Economic ideas every humanities student needs.|Markets and states; growth and inequality; development; economic history
Archaeology|Reading the past from material remains.|Excavation and dating; famous sites; what objects tell us; heritage protection
Art History|Art from cave paintings to contemporary art.|Styles and periods; reading an artwork; art and power; global art traditions
History of Science and Ideas|How great ideas changed the world.|Ancient science; the scientific revolution; Enlightenment; modern science and society
Human Geography|People, places and how they shape each other.|Population and migration; cities; development; globalisation
Ethics and Moral Philosophy|How should we live and act?|Consequentialism, duty and virtue; applied ethics; moral dilemmas; ethics in public life
Cultural Studies|Everyday culture, identity and power.|Popular culture; identity; globalisation of culture; reading cultural texts
"""),
 ("International Law", "⚖️", "#e8c9a0", "Feb 2027 (expected by 10 Feb)", """
Jurisprudence and Legal Theory|What law is and why we obey it.|Natural law and positivism; legal realism; rights and duties; law and morality
Public International Law|The law between states.|Sources of international law; states and recognition; jurisdiction and immunity; state responsibility
Law of Treaties|How international agreements are made, read and ended.|Vienna Convention basics; reservations; interpretation; termination and breach
International Organisations Law|The legal rules of the UN and other bodies.|Legal personality; UN organs; specialised agencies; regional organisations
International Human Rights Law|Rights every person holds and how they are protected.|UDHR and covenants; regional systems; individual complaints; rights in emergencies
International Humanitarian Law|The law of armed conflict.|Geneva Conventions; distinction and proportionality; protected persons; enforcement
International Criminal Law|Crimes that concern the whole world.|Genocide, crimes against humanity and war crimes; ICC and tribunals; individual responsibility; defences
Comparative Constitutional Law|How constitutions differ around the world.|Written and unwritten constitutions; separation of powers; judicial review; rights protection
International Commercial Law|Law of cross-border business deals.|International sale of goods (CISG); agency and distribution; payments; dispute options
International Arbitration and Dispute Resolution|Solving cross-border disputes outside court.|Arbitration agreements; tribunals and procedure; awards and enforcement; mediation
Intellectual Property Law|Protecting ideas, brands and creations across borders.|Patents, trade marks and copyright; TRIPS; licensing; digital IP
Law of the Sea|Rules for oceans, ships and maritime zones.|UNCLOS; territorial sea and EEZ; high seas; maritime disputes
International Environmental Law|Global rules to protect the planet.|Key principles; climate treaties; biodiversity and pollution; compliance
Refugee and Migration Law|Protection of people who cross borders.|Refugee Convention; non-refoulement; statelessness; migrant workers
International Space and Air Law|Rules for aviation and outer space.|Chicago Convention; air traffic rights; Outer Space Treaty; satellites and liability
Cyber and Technology Law|Law for the internet, data and AI.|Cybercrime treaties; data protection; platform liability; AI regulation
International Investment Law|Protection of foreign investors and states.|Bilateral investment treaties; fair treatment and expropriation; investor–state disputes; reform
Private International Law (Conflict of Laws)|Which country's law applies, and which court decides.|Jurisdiction; choice of law; recognition of judgments; family and contract cases
Legal Research and Writing|Find the law and write like a lawyer.|Primary and secondary sources; case reading; legal memos; citation
Moot Court and Legal Advocacy|Argue a case persuasively.|Memorials; oral arguments; answering judges; advocacy ethics
"""),
 ("International Trade", "🚢", "#60a5fa", "Feb 2027 (expected by 13 Feb)", """
International Trade Theory|Why countries trade and who gains.|Comparative advantage; Heckscher–Ohlin; new trade theory; gains and losses from trade
WTO and Global Trade Rules|The multilateral trading system.|GATT and WTO principles; most-favoured nation and national treatment; dispute settlement; current challenges
Free Trade Agreements and Regional Blocs|Trade deals between groups of countries.|FTAs, customs unions and common markets; EU, ASEAN, USMCA, AfCFTA, Mercosur; trade creation and diversion; negotiating FTAs
Import and Export Procedures|Step by step: how goods cross borders.|Registration and licences; export and import flow; clearance; common mistakes
Customs, Tariffs and Incoterms|Duties, classification and delivery terms.|HS classification; tariff types; customs valuation; Incoterms 2020
Trade Finance|Paying and getting paid safely in global trade.|Letters of credit; documentary collections; guarantees; export credit insurance
International Payments and Foreign Exchange|Moving money across borders.|Payment methods; exchange rates; currency risk and hedging; SWIFT and new systems
Global Supply Chain and Logistics|Getting goods from factory to customer worldwide.|Supply chain design; warehousing; transport modes; risks and resilience
Maritime Trade and Shipping|Ships, ports and the documents of sea trade.|Shipping markets; bills of lading; charter parties; ports and containers
Air Cargo and Multimodal Transport|Fast and combined transport of goods.|Air cargo operations; air waybills; multimodal contracts; dangerous goods basics
Trade Compliance and Sanctions|Staying within the rules of international trade.|Export controls; sanctions regimes; screening; penalties and good practice
Digital Trade and E-commerce|Selling across borders online.|Cross-border e-commerce; digital services; data flows; rules for digital trade
Trade and Development|How trade can help developing economies grow.|Trade and poverty; preferences; aid for trade; commodity dependence
Commodity Trading Basics|Oil, metals, grains and how they are traded.|Physical and futures markets; price formation; risk; major exchanges
International Contracts and Negotiation|Making deals that work across cultures.|Key contract clauses; negotiation styles; cultural differences; dispute clauses
Export Marketing|Finding and winning customers abroad.|Market research; entry modes; pricing for export; promotion
Trade Documentation|The paperwork behind every shipment.|Commercial invoice and packing list; certificates of origin; transport documents; checklists
Rules of Origin and Trade Remedies|Where goods come from and how unfair trade is answered.|Rules of origin; anti-dumping; countervailing duties; safeguards
Sustainable and Green Trade|Trade that protects people and the planet.|Carbon border measures; green standards; fair trade; sustainable supply chains
Global Trade Data and Analysis|Reading trade statistics to make decisions.|Trade databases; balance of trade; trade indicators; simple analysis
"""),
 ("Cyber Security", "🔐", "#f472b6", "Feb 2027 (expected by 16 Feb)", """
Cybersecurity Fundamentals|Core ideas of protecting systems and data.|CIA triad; threats and vulnerabilities; controls; security careers
Networking and Network Security|How networks work and how they are defended.|OSI and TCP/IP; firewalls; VPNs; network monitoring
Operating System and Linux Security|Securing Windows and Linux machines.|Users and permissions; patching; hardening; logs
Cryptography|The maths and practice of keeping secrets.|Symmetric and public-key encryption; hashing; digital signatures; TLS
Web Application Security|Protecting websites and web apps.|OWASP Top 10 concepts; authentication; input validation; secure deployment
Cloud Security|Security in AWS, Azure and Google Cloud style platforms.|Shared responsibility; identity in the cloud; configuration risks; monitoring
Identity and Access Management|Making sure only the right people get in.|Authentication and MFA; authorisation; single sign-on; least privilege
Mobile and IoT Security|Protecting phones and connected devices.|Mobile threats; app permissions; IoT risks; securing smart devices
Ethical Hacking Concepts (defence only)|How attackers think, so defenders can stop them.|Phases of an attack; legal and ethical rules; vulnerability scanning concepts; reporting
Malware Analysis (defensive)|Understanding malicious software to stop it.|Types of malware; how infections spread; detection; safe handling
Threat Intelligence|Knowing your enemy: tracking threats and attackers.|Threat actors; indicators of compromise; frameworks like MITRE ATT&CK; sharing intelligence
Security Operations and Incident Response|Detecting and handling security incidents.|SOC roles; SIEM; incident response steps; lessons learned
Digital Forensics|Collecting digital evidence correctly.|Evidence handling; disk and memory basics; timelines; reporting
Secure Coding Practices|Writing software that is hard to break.|Common coding flaws; input handling; secrets management; code review
AI and Machine Learning Security|New risks from AI systems and how to manage them.|Data poisoning; adversarial inputs; prompt injection; safe deployment
Governance, Risk and Compliance|Managing security as an organisation.|Risk assessment; policies; ISO 27001 and NIST concepts; audits
Cyber Law and Global Data Protection|Laws on cybercrime and personal data.|Cybercrime laws; GDPR and other data laws; breach notification; privacy by design
Security Architecture|Designing systems that are secure from the start.|Defence in depth; zero trust; segmentation; secure design reviews
Social Engineering and Human Security|People are the target: phishing and manipulation.|Phishing and pretexting; awareness training; reporting culture; protecting yourself
Business Continuity and Disaster Recovery|Keeping going when things go wrong.|Business impact analysis; backups; recovery plans; testing
"""),
 ("International Business", "🌍", "#fbbf24", "Feb 2027 (expected by 19 Feb)", """
Principles of International Business|How companies operate across borders.|Globalisation; modes of entry; country risk; the multinational company
Global Marketing|Marketing products in many countries.|Standardise or adapt; global branding; pricing and channels; digital marketing abroad
International Finance and Exchange Rates|Money, markets and currencies worldwide.|Exchange rate systems; balance of payments; currency risk; international capital markets
International Accounting (IFRS)|Financial reporting that works across countries.|IFRS basics; financial statements; consolidation; comparing accounts
International Economics|Trade, money and growth between nations.|Trade policy; open-economy macroeconomics; exchange rates; global crises
Cross-Cultural Management|Managing people from different cultures.|Hofstede and other models; leading diverse teams; negotiation; expatriate life
Global Human Resource Management|Hiring, paying and developing people worldwide.|International staffing; pay and benefits; performance; labour standards
Global Operations and Supply Chain|Making and moving products globally.|Sourcing and offshoring; quality; logistics; supply chain risk
Global Strategy|How firms compete in world markets.|Industry analysis; competitive advantage; global vs local strategy; alliances
International Entrepreneurship|Starting businesses that go global.|Opportunity spotting; born-global startups; funding; scaling abroad
Mergers, Acquisitions and Global Investment|Buying, merging and investing across borders.|Types of deals; valuation basics; due diligence; foreign direct investment
International Business Ethics|Doing business responsibly everywhere.|Corruption and bribery laws; labour and human rights; ethical dilemmas; codes of conduct
International Business Communication|Writing and speaking for global business.|Business writing; meetings and presentations; virtual communication; cultural tone
Global Brand Management|Building brands that travel.|Brand identity; brand equity; local adaptation; protecting brands
Emerging Markets|Business in fast-growing economies.|Features of emerging markets; opportunities and risks; institutions; case studies
Sustainable Business and ESG|Profit with responsibility.|ESG basics; sustainability reporting; circular economy; green finance
International Project Management|Delivering projects with global teams.|Project life cycle; planning and scheduling; risk; agile and virtual teams
Digital Business and E-commerce Strategy|Winning online, across borders.|Digital business models; platforms; e-commerce operations; data-driven decisions
International Business Law|Legal rules every global business meets.|Contracts; IP; competition law; dispute resolution
Global Leadership|Leading people and organisations in a global world.|Leadership styles; global mindset; change management; ethics of leadership
"""),
]
