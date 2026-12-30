---
title: Internet and Web
chapter: 5
summary: Computer networks and why we build them, PAN/LAN/MAN/WAN, network devices (modem, Ethernet card, repeater, hub, switch, router, gateway), topologies (mesh, ring, bus, star, tree), the Internet and its applications (WWW, email, chat, VoIP), websites and web pages (static vs dynamic), web servers, hosting and DNS, and browsers (settings, add-ons, plug-ins, cookies) — every NCERT exercise answered.
---
## Chapter coverage

- ✅ 5.1 Introduction to computer networks · packets, nodes, why networks are formed · Activities 5.1, 5.2
- ✅ 5.2 Types of networks · CBSE addition: PAN · 5.2.1 LAN · 5.2.2 MAN · 5.2.3 WAN · Think and Reflect boxes
- ✅ 5.3 Network devices · 5.3.1 modem · 5.3.2 Ethernet card (NIC, MAC address) · 5.3.3 repeater · 5.3.4 hub · 5.3.5 switch · 5.3.6 router (ISP) · 5.3.7 gateway · Activity 5.3
- ✅ 5.4 Networking topologies · 5.4.1 mesh (n(n−1)/2 links) · 5.4.2 ring · 5.4.3 bus · 5.4.4 star · 5.4.5 tree or hybrid · Think and Reflect
- ✅ 5.5 The Internet · ARPANET, ISPs, backbone
- ✅ 5.6 Applications of the Internet · 5.6.1 World Wide Web (HTML, URI/URL, HTTP; web vs Internet) · 5.6.2 electronic mail · 5.6.3 chat · 5.6.4 VoIP
- ✅ 5.7 Website · 5.7.1 purposes of a website · Activity 5.4
- ✅ 5.8 Web page · home page · 5.8.1 static and dynamic web pages
- ✅ 5.9 Web server · error 404
- ✅ 5.10 Hosting of a website · domain names, IP addresses, DNS · 5.10.1 how to host a website · Activity 5.5
- ✅ 5.11 Browser · 5.11.1 browser settings · 5.11.2 add-ons and plug-ins · 5.11.3 cookies
- ✅ NCERT exercise solutions (Q1 to Q17)

> **CBSE 2026-27:** This chapter is Unit 3, *Introduction to Computer Networks* — **10 theory marks**. The syllabus lists: introduction to networks; types of networks (PAN, LAN, MAN, WAN); network devices (modem, hub, switch, repeater, router, gateway); network topologies (star, bus, tree, mesh); introduction to the Internet, URL, WWW and its applications (web, email, chat, VoIP); website: difference between a website and a webpage, static vs dynamic web pages, web server and hosting of a website; web browsers: commonly used browsers, browser settings, add-ons and plug-ins, cookies. In the 2026-27 sample paper: an MCQ on the modem, a fill-in-the-blank on hosting, a 2-mark choice between star topology and VoIP, and a 5-mark campus case study (where to place the server, network type, switch and repeater placement, static vs dynamic website).

## 5.1 Introduction to computer networks

A **network** is a group of two or more similar things or people connected to share something — a road network, a network of friends, an electricity grid. A **computer network** is a group of interconnected computing devices — computers, laptops, phones, printers, servers, smart TVs — that can **share data and resources** with one another. Each device in a network is called a **node**.

Networks may connect devices by **wires** (cables such as twisted pair, coaxial cable, optical fibre) or **wirelessly** (radio waves: Wi-Fi, Bluetooth, mobile networks; infrared; satellite links).

**How data travels.** Data to be sent is broken into small units called **packets**. Each packet carries part of the data plus addresses of the sender and the receiver; the packets may travel by different routes and are reassembled in order at the destination. The rules that the communicating devices follow are called **protocols** (e.g. TCP/IP, HTTP).

**Why networks are formed** — benefits:

- **Resource sharing:** one printer, scanner, storage drive or Internet connection serves many users.
- **Data and information sharing:** files, databases and software can be shared and updated in one place.
- **Communication:** email, chat, video calls and messaging among users.
- **Collaboration:** many people can work on the same document or project.
- **Cost saving and reliability:** shared hardware and software reduce costs; data can be backed up on another node.

Examples of networks: a school computer lab; the network of ATMs of a bank; a mobile phone network; the Internet; a home Wi-Fi network; railway reservation systems.

**Activity 5.1 (answered)** — examples of networks around us: the bank's ATM network, the mobile network, the cable TV network, the school lab LAN, the railway/air ticket reservation network, the Internet.

**Activity 5.2 (answered)** — making a phone a **hotspot**: turn on "Mobile hotspot" in the phone's settings, set a name and a strong password, then connect a laptop's Wi-Fi to it. The phone now acts as a router sharing its mobile data — a small wireless network.

## 5.2 Types of networks

Networks are classified mainly by the **geographical area** they cover and their **data transfer rate** (speed, measured in bits per second: Kbps, Mbps, Gbps).

![Networks by the area they cover: PAN (a few metres), LAN (a building or campus, up to about 1 km), MAN (a city, 30–40 km) and WAN (countries and continents)](diagrams/c12-informatics-practices/ch05-network-types.svg)

### PAN — Personal Area Network (CBSE syllabus)

A **PAN** connects devices around **one person**, within about **10 metres** — a phone connected to wireless earbuds, a smartwatch, a laptop or a printer. It can be wired (USB cable) or wireless (Bluetooth, infrared, a phone hotspot). It is the smallest kind of network.

### 5.2.1 Local Area Network (LAN)

A **LAN** connects computers and devices within a **limited area** — a room, a building, a school or office campus — up to about **1 km**. Devices are linked by Ethernet cables (twisted pair), optical fibre, or wirelessly by Wi-Fi (a **WLAN**). LANs give **high speed**: from 10 Mbps (Ethernet) to 1000 Mbps (Gigabit Ethernet) and more. A LAN is usually owned and managed by one organisation. Example: the computer lab of a school.

**Think and Reflect — minimum Internet speed for a video call?** A one-to-one video call works with about 1–1.5 Mbps in each direction for normal quality, and roughly 3–4 Mbps for HD; audio-only calls need far less (under 100 kbps). Group and HD calls need more. (Figures vary by app.)

### 5.2.2 Metropolitan Area Network (MAN)

A **MAN** is an extended form of LAN covering a **town or city**, roughly **30–40 km**. It is formed by connecting several LANs. Examples: a **cable TV network**, the network connecting all branches of a bank or all colleges of a university within a city, a city-wide Wi-Fi.

### 5.2.3 Wide Area Network (WAN)

A **WAN** connects computers and networks over **large distances** — across states, countries or continents — by joining LANs and MANs through telephone lines, optical fibre, undersea cables or satellites. A WAN is usually not owned by a single organisation (links are leased from telecom providers). Speeds are lower than a LAN's because of distance. The **Internet is the largest WAN** in the world. Other examples: a multinational company's network linking offices in many countries.

**Think and Reflect — a bank's network: LAN, MAN or WAN?** All three: the computers inside one branch form a LAN, the branches in one city may be linked as a MAN, and the network connecting all branches and ATMs across India (and the head office) is a WAN.

| Feature | PAN | LAN | MAN | WAN |
|---|---|---|---|---|
| Area | around one person (~10 m) | building/campus (up to ~1 km) | city (30–40 km) | country/continents |
| Speed | low to moderate | very high | high | lower (varies) |
| Ownership | one person | one organisation | one or more organisations | many (leased lines) |
| Example | phone + earbuds | school lab | cable TV network | the Internet |

## 5.3 Network devices

Special devices connect computers to a network, strengthen signals, and pass data between networks.

![A typical small network: computers connect through Ethernet cards to a switch; the switch connects to a router, which reaches the ISP and the Internet through a modem; a repeater boosts signals on long cable runs](diagrams/c12-informatics-practices/ch05-devices.svg)

### 5.3.1 Modem

**Modem** stands for **MOdulator–DEModulator**. Computers work with **digital** signals, but telephone and cable lines carry **analog** signals. A modem converts digital data into analog signals for sending (**modulation**) and converts the received analog signals back into digital data (**demodulation**). A modem is needed at both ends of such a link. Modems can be external boxes or built into the computer (internal); a DSL or cable modem connects a home to the ISP.

### 5.3.2 Ethernet card

An **Ethernet card**, also called a **Network Interface Card (NIC)** or network adapter, is the hardware inside a computer that connects it to a wired network. It has a port for an Ethernet cable (an RJ45 connector) and supports data rates from 10 Mbps to 1 Gbps (and higher). Every NIC has a unique, permanent **MAC (Media Access Control) address** — a 48-bit physical address burned in by the manufacturer — used to identify the device on the local network. Wireless NICs (Wi-Fi cards) do the same for wireless networks.

### 5.3.3 Repeater

Data signals become weaker (**attenuate**) as they travel along a cable — an Ethernet cable carries data reliably only about **100 metres**. A **repeater** is an analog device that receives a weak signal and **regenerates/amplifies** it to its original strength, so it can travel farther. It does not examine the data. Repeaters are placed on long cable runs, e.g. between two buildings more than 100 m apart.

### 5.3.4 Hub

A **hub** is a simple device that connects several computers (each by a cable to one of its **ports**). Data arriving on any port is **broadcast to all other ports** — every connected computer receives it, and only the intended one keeps it. Because all devices share the same channel, when two send at the same time their data **collide** and must be re-sent, so a hub slows down as the network grows. Hubs are rarely used today.

### 5.3.5 Switch

A **switch** also connects several devices in a LAN, but it is **intelligent**: it reads the **destination address** (MAC address) of each packet and forwards it **only to the port of the intended device**. This reduces unnecessary traffic and collisions, so the network is faster and more secure than with a hub. A switch also does not forward corrupted (malformed) signals. Several switches can be connected to extend a network. A switch is the central device of a **star topology**.

| Hub | Switch |
|---|---|
| broadcasts data to all ports | sends data only to the destination port |
| "dumb" — does not read addresses | "intelligent" — reads MAC addresses |
| more collisions and traffic | fewer collisions, better performance |
| cheaper, older | standard in today's LANs |

### 5.3.6 Router

A **router** connects **different networks** — typically a LAN to another LAN or to the Internet — and decides the best path (**routing**) for each packet to reach its destination, using IP addresses. It can repackage data for a network that uses a different format or packet size. A home **Wi-Fi router** connects home devices to the Internet through the ISP and usually includes a switch and a wireless access point; often it is combined with the modem.

An **Internet Service Provider (ISP)** is a company that provides Internet access to users — e.g. BSNL, Airtel, Jio, ACT, Tata Play Fiber, Hathway.

### 5.3.7 Gateway

A **gateway** is the **entry and exit point** of a network: all data coming in from or going out to other networks passes through it. It connects networks that may use **different protocols** and translates between them. In an organisation, the gateway is usually a router or a dedicated server at the point where the LAN meets the Internet; it often also works as a **firewall** (filtering traffic for security) and may cache data.

| Router | Gateway |
|---|---|
| connects networks that use similar protocols and finds the best route for packets | connects networks that may use different protocols and translates between them |
| works mainly with IP addresses and routing tables | acts as the network's single entry/exit point, often with firewall functions |

**Activity 5.3 (answered)** — ISPs serving a region typically include BSNL, Airtel, Jio, Vi (mobile data), ACT Fibernet, Hathway and local cable operators; check their plans for speed (Mbps), data limit and price.

## 5.4 Networking topologies

The **topology** of a network is the **arrangement** of its nodes and the links between them — its layout. The common topologies are mesh, ring, bus, star and tree (hybrid).

![Five topologies: bus (one backbone cable), star (all nodes to a central switch), ring (each node to two neighbours), mesh (every node to every other) and tree (a hierarchy of stars on a backbone)](diagrams/c12-informatics-practices/ch05-topologies.svg)

### 5.4.1 Mesh topology

Every node is connected **directly to every other node** by a dedicated link. A fully connected mesh of **n** nodes needs **n(n − 1)/2** links (5 nodes → 10 links; 10 nodes → 45 links).

- Advantages: very reliable — if one link fails, data takes another path; heavy traffic is shared; dedicated links are secure.
- Disadvantages: needs a lot of cabling and ports, so it is costly and hard to install; mostly used in WAN backbones and wireless mesh networks.

### 5.4.2 Ring topology

Each node is connected to **exactly two neighbours**, forming a closed **ring**; data travels around the ring in **one direction** (unidirectional) from node to node until it reaches its destination.

- Advantages: simple, cheap; no collisions because data flows one way.
- Disadvantages: a break in any node or link can stop the whole network; adding a node disturbs the ring.

### 5.4.3 Bus topology

All nodes are connected to a **single cable called the backbone (bus)**. Data sent by one node travels along the backbone in both directions and is received by all; only the addressed node accepts it. Terminators at both ends stop signals bouncing back.

- Advantages: cheapest and easiest to set up; needs the least cable.
- Disadvantages: if the backbone fails, the whole network fails; only one node can send at a time, so it slows down with many nodes; faults are hard to locate.

**Think and Reflect — failure of a node in bus vs ring?** In a bus, a failed **node** does not affect others because each node only taps the backbone (but a backbone break brings everything down). In a ring, a failed node usually **breaks the ring**, so data cannot pass and the network stops (unless a dual ring is used).

### 5.4.4 Star topology

Every node is connected by its own cable to a **central device — a hub or switch**. All data passes through the centre.

- Advantages: easy to install, add or remove nodes; a failed node or cable affects only that node; faults are easy to find; high performance with a switch. Most LANs use it.
- Disadvantages: if the **central device fails, the whole network goes down**; needs more cable than a bus.

### 5.4.5 Tree or hybrid topology

A **tree** topology is a **hierarchy**: several star networks are connected to a backbone (a combination of bus and star), with a root node at the top and branches below. A **hybrid** topology is any combination of two or more topologies (star, ring, bus). Trees are used in WANs and large organisations — e.g. a central switch in the main building linked to switches in each block, each serving a star of computers.

- Advantages: expandable; each branch can be managed separately; a fault in one branch does not affect others.
- Disadvantages: if the backbone or root fails, large parts are cut off; complex to configure.

| Topology | Layout | One cable/node fails | Cost |
|---|---|---|---|
| Bus | single backbone | node: no effect; backbone: all fail | lowest |
| Star | central hub/switch | node: only it; centre: all fail | moderate |
| Ring | closed loop, one direction | usually the whole ring stops | low |
| Mesh | everyone to everyone | other paths used | highest |
| Tree | hierarchy of stars | that branch only; root: large part | moderate–high |

## 5.5 The Internet

The **Internet** is the **global network of networks**: millions of computers, servers, phones, smart appliances and other devices across the world connected to one another, all following the common **TCP/IP** protocols. It is the largest WAN.

It began as **ARPANET** (Advanced Research Projects Agency Network), a project of the US Department of Defense that first connected four university computers in **1969**; it grew to link more networks and opened to the public in the 1990s.

**How it is organised:** users connect through an **ISP**; local ISPs connect to regional networks; regional networks connect to national and international **backbone** networks made of high-capacity optical-fibre and undersea cables. No single body owns the Internet. Every device on it is identified by an **IP address** (e.g. 142.250.183.110).

## 5.6 Applications of the Internet

The Internet carries many services. Four important ones: the World Wide Web, email, chat and VoIP. (Others: online banking and shopping, e-learning, social media, cloud storage, video streaming, e-governance.)

### 5.6.1 World Wide Web (WWW)

The **World Wide Web** is an **information system of interlinked documents and resources** (web pages) stored on computers all over the Internet and accessed through a browser. It was invented by **Sir Tim Berners-Lee** at CERN in **1990**. Three fundamental technologies form its base:

- **HTML (HyperText Markup Language)** — the language in which web pages are written; it describes the structure of a page and its **hyperlinks** (links to other pages).
- **URI / URL** — every resource on the web has a unique address. A **URL (Uniform Resource Locator)** is the address of a web resource, e.g. `https://www.ncert.nic.in/textbook.php`. A URI (Uniform Resource Identifier) is the general term for such identifiers; a URL is the most common kind.
- **HTTP (HyperText Transfer Protocol)** — the set of rules by which browsers request pages from web servers and servers send them back. **HTTPS** is its secure, encrypted version.

**Parts of a URL** — `https://www.example.com/books/list.html`:

| Part | Example | Meaning |
|---|---|---|
| protocol | `https://` | how the resource is fetched |
| domain name | `www.example.com` | the website's address (the server) |
| path / file | `/books/list.html` | the folder and page on that server |

In a domain name the last part is the **top-level domain**: `.com` (commercial), `.org` (organisation), `.edu`, `.gov`, `.net`, and country codes such as `.in`, `.uk`, `.au`.

**The Web is not the Internet.** The Internet is the **network infrastructure** — the hardware, cables, devices and protocols connecting computers. The Web is **one service that runs on the Internet**, made of linked web pages accessed by HTTP. Email, VoIP, file transfer and online games also use the Internet without being part of the Web.

### 5.6.2 Electronic mail (email)

**Email** is the exchange of digital messages over the Internet. A message can go to one or many recipients at once and can carry **attachments** — documents, images, audio, video. An email address has the form `username@domain` (e.g. `student@school.edu.in`). Messages are stored on **mail servers**, so the receiver need not be online when a mail is sent.

Common email facilities: compose and send; reply; reply to all; forward; attachments; **CC** (carbon copy — other recipients, visible to all); **BCC** (blind carbon copy — recipients hidden from others); inbox, sent, drafts, spam and trash folders; address book/contacts; search; filters and labels; auto-reply; signatures; marking as important or starring.

Email service providers: Gmail (Google), Outlook.com (Microsoft), Yahoo Mail, Zoho Mail, Rediffmail.

### 5.6.3 Chat

**Chat** (instant messaging) is **real-time** text communication between two or more people over the Internet: what one types appears on the others' screens almost immediately. Modern chat apps also support voice and video calls, group chats, sharing of files, photos and location, and emojis. Examples: WhatsApp, Telegram, Signal, Google Chat, Microsoft Teams, Slack.

### 5.6.4 Voice over Internet Protocol (VoIP)

**VoIP** is the technology for making **voice (and video) calls over the Internet** instead of ordinary telephone lines. The caller's voice is converted from analog to digital, broken into **packets** and sent over the Internet using the IP protocol; at the other end the packets are reassembled and converted back to sound. VoIP calls can be made from a computer, a smartphone app or a special IP phone. Examples: WhatsApp calls, Skype, Google Meet, Zoom.

- Advantages: cheaper than traditional calls (especially international ones); portable — usable anywhere with Internet; can carry video, conferencing and file sharing in the same call.
- Disadvantages: call quality depends on Internet speed and stability (delay, echo, dropped calls); needs electricity and Internet — no service during an outage; emergency calling may be limited.

## 5.7 Website

A **website** is a **collection of related web pages** (with images, videos and other files) that share a single **domain name** and are stored on a **web server**, usually linked to one another with hyperlinks and managed by one person or organisation. Example: `https://ncert.nic.in` is the website of NCERT; each of its textbook, syllabus and notice pages is a web page.

### 5.7.1 Purpose of a website

- **Selling products or services** — e-commerce sites (online shops, ticket booking).
- **Publishing information** — news, government notices, school information, Wikipedia.
- **Communication** — social networking, forums, webmail.
- **Entertainment** — music, video streaming, online games.
- **Education** — e-learning, online courses, digital textbooks.
- **Distributing software and content** — downloads, app stores.
- **Showcasing** — a business, a portfolio or a personal blog.

**Activity 5.4 (answered)** — on a school's website, note the URLs of different pages: the home page (`https://www.myschool.edu.in/`), the admissions page (`…/admissions.html`), the gallery (`…/gallery/`). They share the same domain and differ only in the path.

## 5.8 Web page

A **web page** is a single **document on the World Wide Web**, displayed in a browser, identified by its own URL. It is written in **HTML**; its look (colours, fonts, layout) is set with **CSS (Cascading Style Sheets)**; and **scripts** such as **JavaScript** make it interactive (forms, menus, animations). A page can contain text, images, audio, video and hyperlinks.

The **home page** is the first page that opens when a website is visited; it introduces the site and links to its other pages.

| Website | Web page |
|---|---|
| a collection of related web pages under one domain | a single document of a website |
| has a domain name, e.g. `www.ncert.nic.in` | has its own URL, e.g. `https://ncert.nic.in/textbook.php` |
| e.g. the whole NCERT site | e.g. NCERT's textbook page |

### 5.8.1 Static and dynamic web pages

A **static web page** shows the **same content to every visitor, every time**; the content changes only when the developer edits the HTML file. Static pages are written in HTML and CSS, are quick to load and easy to build, but cannot respond to the user. Example: a school's "About us" page, a resume page.

A **dynamic web page** shows **content that changes** with the user, time or input; the page is generated or updated when it is requested, often with data from a **database**. It uses server-side scripts (PHP, Python, ASP.NET, JSP) and client-side JavaScript. Example: an exam-result page that shows each student's own marks after they enter a roll number, a shopping cart, a social-media feed, a weather page.

| Static web page | Dynamic web page |
|---|---|
| same content for every user | content varies by user/time/input |
| written in HTML/CSS only | uses scripting (JavaScript, PHP, Python …) and databases |
| changed only by editing the file | updated automatically from data |
| loads fast, simple, cheap | slower to build, more complex |
| e.g. an "About us" page | e.g. a bank account statement page |

## 5.9 Web server

A **web server** is a computer (the **hardware**), together with **software**, that **stores websites and delivers their web pages** to users' browsers on request. When you type a URL, your browser (the **client**) sends an HTTP request to the web server; the server finds the page and sends it back as an HTTP response, and the browser displays it. If the requested page is not found on the server, it replies with the status **"404 Not Found"** (Error 404). Popular web server software: Apache HTTP Server, Nginx, Microsoft IIS.

## 5.10 Hosting of a website

**Web hosting** is the service of **storing a website's files on a web server** that is permanently connected to the Internet, so that anyone can visit the site at any time. Companies that provide this storage are **web hosting providers**; hosting may be free (with limits) or paid.

**Domain names and IP addresses.** Each server on the Internet has a numeric **IP address** (e.g. 103.52.37.100), which is hard to remember. So websites use **domain names** (e.g. `ncert.nic.in`). The **Domain Name System (DNS)** is the Internet's "phone book": **DNS servers** translate a domain name into the IP address of the server that hosts it. This translation is called **domain name resolution**.

![Visiting a website: the browser asks a DNS server for the IP address of the domain, then sends an HTTP request to that web server, which returns the page (or Error 404 if it does not exist)](diagrams/c12-informatics-practices/ch05-dns-hosting.svg)

**Activity 5.5 (answered)** — free hosting options include GitHub Pages, Google Sites, Netlify and WordPress.com's free plan; paid hosts include many commercial providers offering shared, VPS and dedicated servers. Compare storage, bandwidth, custom-domain support and price.

### 5.10.1 How to host a website

1. **Choose a web hosting provider** and a hosting plan (shared, dedicated, cloud) that suits the site's size and traffic.
2. **Register a domain name** — check it is available and buy it from a domain registrar for a period (e.g. one year), with a suitable extension (.com, .in, .org).
3. **Set up the account**: the host gives login details (control panel, FTP) for the server.
4. **Upload the website's files** (HTML, CSS, images, scripts, database) to the server.
5. **Map the domain name to the server's IP address** in the DNS settings, so that DNS servers can direct visitors to the site. Once DNS updates spread, the site is live.

## 5.11 Browser

A **web browser** is **software used to access and view web pages** on the World Wide Web. It sends requests to web servers using HTTP/HTTPS, receives HTML, CSS, scripts and media, and displays the page; it lets us follow hyperlinks, go back and forward, bookmark pages, download files and keep a history. Commonly used browsers: **Google Chrome, Mozilla Firefox, Microsoft Edge, Apple Safari, Opera**. **Mosaic** (1993) was the first widely popular graphical browser and made the Web easy for ordinary users; it was followed by Netscape Navigator and Internet Explorer. (The very first browser, WorldWideWeb, was written by Tim Berners-Lee in 1990.)

### 5.11.1 Browser settings

Every browser has a settings/options page (in Firefox: ☰ menu → Settings; in Chrome: ⋮ menu → Settings) where the user can control:

- **General / startup**: the home page, what opens at startup, default browser, language, default download folder and whether to ask where to save each file.
- **Search**: the default search engine and search suggestions.
- **Privacy and security**: clearing **browsing history, cookies and cache**; blocking third-party cookies and trackers; "Do Not Track"; permissions for location, camera, microphone and notifications; pop-up blocking; safe-browsing warnings about dangerous sites; HTTPS-only mode.
- **Passwords and autofill**: saving passwords, addresses and payment details (and turning this off on shared computers).
- **Appearance**: theme, font size, zoom.
- **Extensions/add-ons** management.

A **private / incognito window** does not save history, cookies or form data after it is closed — useful on shared computers (but it does not hide activity from the network or websites).

### 5.11.2 Add-ons and plug-ins

- A **plug-in** is a complete program, often from a third party, that the browser uses to handle **content it cannot handle by itself** — e.g. the old Adobe Flash Player plug-in for Flash animations and videos, or a PDF viewer. A plug-in can usually be used by more than one browser and runs only for that type of content.
- An **add-on (extension)** is a small program that **adds a particular function or feature to the browser itself** — an ad blocker, a dictionary, a grammar checker, a password manager, a screenshot tool, a translator. Add-ons are installed from the browser's own store (Chrome Web Store, Firefox Add-ons).

| Plug-in | Add-on / extension |
|---|---|
| separate program to run special content | adds a feature to the browser |
| works with the content type, possibly many browsers | made for a particular browser |
| e.g. Flash Player (now discontinued), media players | e.g. ad blocker, dictionary, grammar tool |

Install only trusted extensions: they can read the pages you visit. (Flash Player reached end of life on 31 December 2020; modern browsers play video with built-in HTML5 support instead.)

### 5.11.3 Cookies

A **cookie** is a **small text file stored on the user's computer by the browser** at the request of a website, to **remember information about the user** — login status, items in a shopping cart, language and other preferences, pages visited. When the user visits the site again, the browser sends the cookie back so the site can personalise the experience. Cookies themselves are generally harmless (they are not programs and cannot carry viruses), but **third-party/tracking cookies** can be used to follow a user across sites for advertising, which raises privacy concerns. Users can view, delete or block cookies from the browser's privacy settings.

## Key terms

- **Node** — any device on a network; **packet** — small unit of data sent over a network.
- **Protocol** — set of rules for communication (TCP/IP, HTTP).
- **PAN, LAN, MAN, WAN** — networks by area.
- **MAC address** — physical address of a network card; **IP address** — logical address of a device on the Internet.
- **Topology** — layout of a network.
- **ISP** — company that provides Internet access.
- **URL** — address of a web resource; **DNS** — system that converts domain names to IP addresses.
- **Web server / web hosting** — computer that serves websites / service of storing a site on one.
- **Cookie** — small text file a website stores via the browser.

## Summary / Key points to remember

- Networks share data and resources; data travels in packets following protocols.
- PAN (~10 m) < LAN (~1 km) < MAN (30–40 km) < WAN (countries); the Internet is the largest WAN.
- Modem: digital ↔ analog. NIC: connects a computer (MAC address). Repeater: regenerates signals (~100 m). Hub: broadcasts. Switch: sends to the right port. Router: connects networks and routes. Gateway: entry/exit point, connects different protocols.
- Mesh needs n(n−1)/2 links; ring is one-way; bus has one backbone; star has a central switch; tree is a hierarchy.
- WWW (Tim Berners-Lee, 1990) = HTML + URL + HTTP; the Web runs on the Internet.
- Static pages are the same for all; dynamic pages change and use databases.
- Hosting puts a site on a server; DNS maps domain names to IP addresses; Error 404 = page not found.
- Browsers: settings, add-ons (features), plug-ins (programs for content), cookies (small text files).

## Common mistakes in the exam

1. Saying the WWW and the Internet are the same.
2. Saying a switch broadcasts to all ports (that is a hub).
3. Calling a repeater an amplifier of data "that checks addresses" — it only regenerates signals.
4. Placing a repeater on a short cable — it is needed only where the cable is longer than about 100 m.
5. Writing that cookies are viruses or programs.
6. Confusing website (collection) with web page (single document).

## NCERT exercise solutions

**Q1. Fill in the blanks.**
(a) Data that is transmitted over a network is divided into small chunks called **packets**.
(b) The set of rules that the devices of a network follow to communicate is called a **protocol**.
(c) A LAN can extend up to about **1 km**.
(d) A **router** is used to connect a LAN to the Internet.
(e) **Tree** topology is a hierarchical topology.
(f) **URL** (Uniform Resource Locator) is the naming convention used to identify and access resources on the Internet.
(g) A **website** is a collection of related web pages.
(h) A computer that provides services to other computers or programs on a network is called a **server** (web server for web pages).

**Q2. Expand the following.** (a) ARPANET — Advanced Research Projects Agency Network. (b) ISP — Internet Service Provider. (c) URL — Uniform Resource Locator.

**Q3. Name the device that (a) performs modulation and demodulation — a modem; (b) regenerates weak signals — a repeater.**

**Q4. Differentiate between:**

(a) **MAN and WAN** — A MAN covers a city or town (about 30–40 km), connecting LANs within it, and is usually owned by one or a few organisations (e.g. a cable TV network); a WAN covers states, countries or continents, connecting LANs and MANs through leased lines and satellites, is owned by many parties, and is usually slower over long distances (e.g. the Internet).

(b) **Website and web page** — A website is a collection of related web pages under one domain name, stored on a web server (e.g. `ncert.nic.in`); a web page is a single document of a website with its own URL, viewed in a browser (e.g. NCERT's textbook page).

(c) **Router and gateway** — A router connects two or more networks and selects the best path for each packet using IP addresses; a gateway is the single entry and exit point of a network that connects it to other networks which may use different protocols, translating between them (and often acting as a firewall). Every gateway includes routing, but its main job is to be the doorway between dissimilar networks.

(d) **Bus and star topology** — In a bus, all nodes share one backbone cable; it is cheap and needs little cable, but a backbone failure stops the whole network and performance falls as nodes increase. In a star, each node has its own cable to a central hub/switch; it is easy to install and to find faults, and one node's failure does not affect others, but if the central device fails the whole network fails and more cable is needed.

(e) **Static and dynamic web pages** — A static page shows the same fixed content to every user and changes only when its HTML is edited (e.g. an "About us" page); a dynamic page's content is generated when requested and can differ by user, time or input, often using scripts and a database (e.g. a results page showing each student's marks).

**Q5. What is a network? Why is it required?**
A network is a group of two or more interconnected computing devices that can exchange data and share resources, connected by wired or wireless media. It is required for **resource sharing** (printers, storage, Internet connection), **data sharing** (files, databases), **communication** (email, chat, video calls), **collaboration** on shared work, and **cost saving and reliability** (shared hardware/software and backup).

**Q6. Give two examples of networks.**
(i) The LAN of a school's computer lab. (ii) The Internet (also: a bank's ATM network, a mobile phone network, a cable TV network).

**Q7. Give three applications of the Internet.**
(i) The World Wide Web — browsing information. (ii) Email — sending messages and attachments. (iii) VoIP and chat — voice/video calls and instant messaging. (Others: online banking, e-commerce, e-learning, social networking.)

**Q8. Name any two email service providers.**
Gmail (Google) and Outlook.com (Microsoft); also Yahoo Mail, Zoho Mail, Rediffmail.

**Q9. Write short notes on VoIP.**
Voice over Internet Protocol is the technology of making voice and video calls over the Internet. The voice is digitised, divided into data packets and sent over IP networks; the receiver's device reassembles the packets and converts them back into sound. Calls can be made from computers, smartphone apps (WhatsApp, Skype, Google Meet) or IP phones. VoIP is cheap — especially for long-distance calls — portable, and can combine voice, video and file sharing; but call quality depends on the Internet connection, and it does not work without power and Internet.

**Q10. What is the role of DNS (Domain Name System)?**
DNS translates human-friendly **domain names** (e.g. `www.cbse.gov.in`) into the numeric **IP addresses** of the servers that host them, because computers locate each other only by IP address. When a URL is entered, the browser asks a DNS server for the IP address of the domain and then connects to that address. DNS is a distributed system of servers across the Internet — its "phone book".

**Q11. Identify the topology.**
(a) Each node is connected with the help of a single co-axial cable — **bus topology**.
(b) Each node is connected with the help of an independent cable to a central switching device — **star topology**.

**Q12. Explain the difference between the World Wide Web and the Internet with examples.**
The **Internet** is the worldwide **network of networks** — the physical and logical infrastructure of computers, cables, routers, satellites and the TCP/IP protocols that connect devices. The **World Wide Web** is one **service that runs on the Internet**: a system of interlinked web pages written in HTML, identified by URLs and fetched with HTTP through a browser. For example, opening `https://www.wikipedia.org` in a browser uses the Web, which travels over the Internet; but sending a WhatsApp message, making a Skype (VoIP) call or downloading email in an app uses the Internet without using the Web. So the Web depends on the Internet, but the Internet is much more than the Web.

**Q13. Sending a trip report with images and videos to a mentor over the Internet.**
Write the report and attach it to an **email** to the mentor's email address. Images can be attached directly; since videos are large and email attachments are limited in size (about 25 MB for common providers), upload the videos (or the whole folder) to a **cloud storage service** (e.g. Google Drive, OneDrive) and share the link in the email, or compress (zip) the files before attaching. Give a clear subject line and a short message. Alternatively the files can be shared through a chat app or a shared online folder.

**Q14. A rural handicrafts business wants to advertise on a social platform. Which Internet service, and why?**
It should use the **World Wide Web — social networking websites and apps** (for example a business page on Facebook or Instagram, a YouTube channel, or WhatsApp Business), and if possible its own simple **website**. These reach a very large audience at very low cost, allow photos and videos of products, two-way communication with customers through comments and chat, and can link to online payment and e-commerce sites for selling across India and abroad.

**Q15. How can a user change the privacy settings of a browser?**
Open the browser's menu → **Settings** (Options) → **Privacy and security**. There the user can: clear browsing data (history, cookies, cached files); block third-party cookies and trackers or enable strict tracking protection; turn on "Do Not Track"; set site permissions for location, camera, microphone, notifications and pop-ups; choose not to save passwords or form data; enable safe browsing and HTTPS-only mode. In Firefox: ☰ → Settings → Privacy & Security; in Chrome: ⋮ → Settings → Privacy and security.

**Q16. A user cannot play a video and is asked to install the Flash plug-in. How can it be added to the browser?**
Historically: download the plug-in installer from the official vendor's website (Adobe Flash Player), close the browser, run the installer, then restart the browser and allow the plug-in to run for that site (in the browser's add-ons/plug-ins or site settings). **Today**, Adobe ended support for Flash on 31 December 2020 and all major browsers have removed it, so it cannot and should not be installed; such a prompt is likely a **fake/malicious download**. Use the website's HTML5 player or another trusted source instead. In general, install plug-ins and add-ons only from official sources or the browser's own add-on store.

**Q17. A user typed a URL and got "Error 404". Why, and how can it be avoided?**
Error 404 ("Not Found") means the browser reached the web server, but the server could not find the requested page. Causes: the URL was typed wrongly; the page has been deleted or moved to another address; or the link that was followed is broken/out of date. To avoid it: check the spelling of the URL (including the path and file name), go to the site's home page and navigate or use its search, use bookmarks or links from the site itself, and (for site owners) redirect old addresses to new pages and fix broken links.

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** A school lab has 30 computers connected through a hub, and students complain the network slows down when everyone downloads at once. Explain why, and what device should replace the hub.

::: solve
Step: A hub broadcasts every incoming packet to all its ports.
Step: All 30 computers share one channel, so simultaneous transmissions collide and must be re-sent.
Step: More users means more broadcasts and collisions, so the network slows down.
Step: A switch reads the destination MAC address and sends each packet only to the right port, cutting traffic and collisions.
Answer: A hub does not know which computer a packet is meant for, so it broadcasts every packet to all its ports. All 30 computers therefore share the same channel; when several send at the same time, their data collide and must be re-sent, and every computer also receives traffic meant for others. As usage increases, collisions and unnecessary traffic grow and the network slows down. The hub should be replaced by a switch, which reads the destination MAC address of each packet and forwards it only to the intended port, so several pairs can communicate at once with far fewer collisions and better security.
:::

**Q2.** How many cables are needed to connect 6 computers in a full mesh, and in a star? Give one advantage of each choice.

::: solve
Step: A full mesh connects every pair directly: n(n − 1)/2 links.
Step: For n = 6: 6 × 5 / 2 = 15 cables.
Step: A star needs one cable from each computer to the central switch: 6 cables (plus the switch).
Step: Mesh is most reliable (alternate paths); star is cheaper and easier to manage.
Answer: In a full mesh every computer is connected directly to every other, so the number of links is n(n − 1)/2 = 6 × 5/2 = 15 cables, and each computer needs 5 ports. In a star each computer is connected by one cable to a central hub or switch, so only 6 cables are needed. The mesh is highly reliable — if one link fails, data takes another path — and secure, because every link is dedicated. The star is much cheaper and easier to install, and adding a computer or finding a fault is simple, although the whole network depends on the central switch.
:::

### Long answer question (5 marks)

**Q3.** "Gyan Vidyalaya" has four blocks — Admin, Senior, Junior and Hostel. Distances: Admin–Senior 120 m, Admin–Junior 60 m, Admin–Hostel 250 m, Senior–Junior 80 m. Computers: Admin 40, Senior 80, Junior 30, Hostel 15. (a) Where should the server be placed? (b) Suggest a cable layout. (c) Where are repeaters needed? (d) Where should switches be placed? (e) Which device connects the campus to the Internet, and what type of network is the campus?

::: solve
Step: The server goes in the block with the most computers to keep most traffic local: the Senior block (80).
Step: A star layout from the Senior block is one option; linking each block to its nearest neighbour gives the shortest cable.
Step: Cable runs over about 100 m need a repeater: Admin–Senior (120 m) and Admin–Hostel (250 m).
Step: Every block needs a switch to connect its own computers.
Step: A router with a modem/firewall gateway connects to the ISP; the campus network is a LAN.
Answer: (a) The server should be in the Senior block, because it has the most computers (80), so most traffic stays within the block — the usual rule for such case studies is to place the server where the number of computers is largest.
Answer: (b) A star (tree) layout with the Senior block as the hub: Senior–Admin, Senior–Junior and Admin–Hostel (the Hostel is closest to Admin, and 250 m from it). For the least total cable, connect Senior–Junior (80 m), Junior–Admin (60 m) and Admin–Hostel (250 m) = 390 m, in place of Senior–Admin (120 m). (c) A repeater is needed on any link longer than about 100 m: between Admin and Hostel (250 m), and between Admin and Senior if that link is used (120 m). Links of 60 m and 80 m need none.
Answer: (d) A switch is needed in every block (Admin, Senior, Junior, Hostel) to connect that block's computers in a star and link them to the campus backbone. (e) A router (with a modem from the ISP, working as the gateway and firewall) placed in the server block connects the campus to the Internet. Since all blocks are on one campus, well within about 1 km, the network is a LAN; optical fibre can be used for the longer inter-block links for speed and reliability.
:::

## Practice questions

1. (1 mark) Which device converts digital signals to analog and back? (a) switch (b) modem (c) hub (d) router
2. (1 mark) Fill in the blank: Storing a website's files on a server connected to the Internet is called web ______.
3. (1 mark) Which topology needs a terminator at both ends of the cable?
4. (2 marks) Give two differences between a hub and a switch.
5. (2 marks) What is a cookie? Is it harmful?
6. (3 marks) Identify the network type: (a) a smartwatch synced with a phone, (b) branches of a college spread across one city, (c) the computers of an office in Delhi linked to its office in London.
7. (3 marks) Write the parts of the URL `https://www.cbse.gov.in/cbsenew/results.html` and state the role of each.
8. (4 marks) A company's website shows the same product list to everyone, but the company now wants each logged-in customer to see their own order history. What change is needed? Explain with the terms static and dynamic web page, web server and database.

### Answers

1. (b) modem.
2. hosting.
3. Bus topology.
4. A hub broadcasts every packet to all ports, while a switch sends it only to the destination port; a hub causes more collisions and is slower and less secure, while a switch reads MAC addresses and gives better performance.
5. A cookie is a small text file that a website stores on the user's computer through the browser to remember information such as login status, preferences or cart items. Cookies are not programs and cannot carry viruses, so they are generally harmless; but third-party tracking cookies can affect privacy, so they can be blocked or deleted in browser settings.
6. (a) PAN (b) MAN (c) WAN.
7. `https://` — protocol (secure HTTP), how the page is fetched; `www.cbse.gov.in` — domain name of the web server (`.in` is the top-level domain for India, `gov` shows a government site); `/cbsenew/results.html` — path: the folder and the page file on that server.
8. The product list is a static page — the same HTML for every visitor. Order history differs for each customer, so the site needs a dynamic web page: when a customer logs in, a server-side script on the web server reads that customer's orders from a database and builds the page for that customer alone. The site therefore needs scripting (e.g. PHP or Python) and a database connected to the web server, and its hosting plan must support them.
