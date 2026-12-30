---
title: Computer Networks
chapter: 7
summary: What a computer network is, how networking grew from ARPANET to the Internet, PAN/LAN/MAN/WAN, network devices, topologies, MAC and IP addresses, the Internet, WWW and IoT, DNS, CBSE web-services topics (HTML vs XML, domain names, URL, websites, browsers, servers, hosting) and the 5-mark network-design case study. NCERT Class 12 Computer Science, Chapter 10, with every exercise solved.
---
## Chapter coverage

Every part of NCERT Computer Science Class XII, Chapter 10 "Computer Networks", in book order, followed by the CBSE topics the chapter does not cover:

- ✅ 10.1 Introduction to Computer Networks · nodes, packets, wired and wireless links · advantages and disadvantages · Activity 10.1 (real-world networks)
- ✅ 10.2 Evolution of Networking · the timeline from 1961 to 1997 · ARPANET, NSFNET and the Internet · "Explore and find out" (speed needed for a video call)
- ✅ 10.3 Types of Networks · 10.3.1 PAN · 10.3.2 LAN · 10.3.3 MAN · 10.3.4 WAN · Activity 10.2 (mobile hotspot) · the bank-network question · comparison table
- ✅ 10.4 Network Devices · 10.4.1 Modem · 10.4.2 Ethernet Card · 10.4.3 RJ45 · 10.4.4 Repeater · 10.4.5 Hub · 10.4.6 Switch · 10.4.7 Router · 10.4.8 Gateway · ISP note · Activity 10.3 (ISPs in your area) · CBSE addition: Wi-Fi card (and bridge)
- ✅ 10.5 Networking Topologies · 10.5.1 Mesh (the n(n−1)/2 note) · 10.5.2 Ring · 10.5.3 Bus · 10.5.4 Star · 10.5.5 Tree or Hybrid · what happens when a node fails · comparison table
- ✅ 10.6 Identifying Nodes in a Networked Communication · 10.6.1 MAC Address · Activity 10.4 (find your MAC address) · MAC vs IMEI · 10.6.2 IP Address (IPv4, IPv6) · MAC vs IP table
- ✅ 10.7 Internet, Web and the Internet of Things · 10.7.1 The World Wide Web (HTML, URI/URL, HTTP) · IoT and the road-safety activity
- ✅ 10.8 Domain Name System · 10.8.1 DNS Server · root servers · name resolution step by step
- ✅ CBSE syllabus addition: Introduction to web services · HTML vs XML · domain names and TLDs · URL · website and web page (static/dynamic) · web browser · web server · web hosting
- ✅ CBSE syllabus addition: Case study, designing a network (two fully worked cases)
- ✅ Summary, key terms and common mistakes
- ✅ NCERT exercise solutions (all 16 questions)

> **CBSE 2026-27:** This chapter belongs to **Unit 2: Computer Networks**, which carries **10 marks** in the 70-mark theory paper (the unit is shared with Chapter 8, Data Communication). From this chapter the syllabus asks for: evolution of networking (introduction to computer networks, ARPANET, NSFNET, Internet); IP address; network devices (modem, Ethernet card, RJ45, repeater, hub, switch, router, gateway, Wi-Fi card); types of networks (PAN, LAN, MAN, WAN) and network topologies (bus, star, tree); and introduction to web services (WWW, HTML, XML, domain names, URL, website, web browser, web servers, web hosting). Board papers almost always carry a **4–5 mark case study** in which you design a campus network, so that pattern is worked out in full near the end of this chapter.

## 10.1 Introduction to Computer Networks

A **computer network** is a group of two or more computing devices linked together so that they can **exchange data and share resources**. The link may be a cable (wired) or radio/infrared/microwave signals travelling through the air (wireless).

Some networks you already use:

- the computer lab in your school, where every computer can print to one shared printer;
- the mobile phone network that carries your calls and messages;
- the network of ATMs of a bank, all linked to the bank's central computers;
- the Wi-Fi at home, which links your phone, laptop and smart TV to each other and to the Internet;
- the Internet itself, a network made of millions of smaller networks.

### Nodes

Every device attached to a network is called a **node** (or host). A node can be:

- an **end device** such as a computer, laptop, smartphone, printer, server or smart TV, or
- a **network device** whose job is to move data along, such as a modem, hub, switch, bridge or router.

### How data travels: packets

When you send a photo to a friend, the photo is not sent as one big block. It is cut into small pieces called **packets**. Each packet carries a part of the data plus extra information (such as the sender's and receiver's addresses). Packets travel through the network, possibly by different routes, and the receiving computer puts them back together in the correct order. Sending data in packets lets many users share the same links fairly and lets a lost packet be re-sent without re-sending the whole file.

### Why we network computers (advantages)

| Advantage | What it means | Example |
|---|---|---|
| Resource sharing | One device or file can be used by many | 40 computers in a lab share one printer and one Internet connection |
| Communication | People can exchange messages, voice and video quickly and cheaply | e-mail, chat, video conferencing |
| Data sharing and central storage | Files kept on one server can be opened from any node | school records on a central server |
| Cost saving | Fewer devices and licences need to be bought | one scanner for a whole office |
| Reliability and backup | Copies of data can be kept on more than one node | if one computer fails, the data is still on the server |

### Limitations

- **Security risk:** data on a network can be read or stolen by intruders if it is not protected.
- **Spread of malware:** a virus on one node can reach the others.
- **Set-up and maintenance cost:** cables, devices and trained staff cost money.
- **Dependence:** if a central server or device fails, many users are affected.

### Activity 10.1: Networks around us

The word *network* is used for any set of things connected so that something can flow between them. Besides computer networks, you can list: the railway network (stations linked by tracks), the road network, the electricity grid, the postal network, a social network (people linked by friendship), the network of bank branches and ATMs, and the cable TV network. In each case identify what the "nodes" are and what flows along the links.

## 10.2 Evolution of Networking

Computer networking began as a research project in the 1960s and grew, step by step, into today's Internet. The NCERT timeline gives these milestones:

| Year | Milestone |
|---|---|
| 1961 | The idea of ARPANET is conceived. |
| 1969 | ARPANET starts working, connecting two nodes: the University of California, Los Angeles (UCLA) and the Stanford Research Institute (SRI). |
| 1971 | Network messaging (e-mail) is developed; the symbol `@` comes into use to mean "at" in e-mail addresses. |
| 1974 | The term "Internet" is coined. ARPANET technology also goes into commercial use, under the name Telenet. |
| 1982 | TCP/IP is adopted as the standard protocol on ARPANET. |
| 1983 | The Domain Name System (DNS) is introduced. |
| 1986 | The National Science Foundation (USA) builds NSFNET, bringing network connectivity to many more people. |
| 1990 | HTML and URL are developed at CERN by Tim Berners-Lee, giving birth to the World Wide Web. |
| 1997 | The first version of the Wi-Fi standard (IEEE 802.11) is introduced. |

### ARPANET

**ARPANET** stands for **Advanced Research Projects Agency Network**. It was set up by an agency of the US Department of Defense to link computers at universities and research laboratories so that researchers could share data and computing power. It was the first major network to use **packet switching**, and it became the seed from which the Internet grew. Over time more and more networks were connected to it.

### NSFNET

**NSFNET** (National Science Foundation Network), started in 1986, was a faster network built to connect supercomputer centres and universities across the USA. It was meant for academic and research use and carried far more traffic than ARPANET, so it became the main "backbone" to which other networks connected.

### Internet

Once ARPANET, NSFNET and many other networks were joined using the common TCP/IP rules, the result was a single worldwide **network of networks**, the **Internet**. Later, commercial companies (Internet Service Providers) were allowed to connect, and the Internet opened up to the general public. With the World Wide Web (1990) and Wi-Fi (1997), it became the everyday tool it is today.

In short: **ARPANET (1969) → NSFNET (1986) → Internet (a global network of networks)**.

### Explore and find out: speed needed for a video call

Video calling apps state a minimum Internet speed (bandwidth) in their help pages. As a rough guide, a one-to-one standard-quality video call works on about 1 Mbps in each direction, and HD video or group calls need a few Mbps. Audio-only calls need much less. If the speed falls below this, the picture freezes or becomes blurred. (Check the help page of any one app to see its exact figures.)

## 10.3 Types of Networks

Networks are classified mainly by the **geographical area they cover**. Going from smallest to largest:

![Nested boxes showing that a PAN (about 10 m) sits inside a LAN (up to about 1 km), which sits inside a MAN (a city, about 30–40 km), which sits inside a WAN (countries and the world)](diagrams/c12-computer-science/ch07-network-types.svg)

### 10.3.1 Personal Area Network (PAN)

A **PAN** links the personal devices of **one person** that are within about **10 metres** of each other.

- **Wired PAN:** devices joined with USB cables, for example a laptop connected to a printer or a phone connected to a laptop by a USB cable.
- **Wireless PAN:** devices joined by Bluetooth or infrared, for example a smartphone paired with wireless earbuds, a smartwatch or a wireless mouse.

### Activity 10.2: Make a PAN with a mobile hotspot

Turn on the **hotspot** feature on a smartphone that has mobile data. Connect a laptop or another phone to that hotspot through Wi-Fi. The phone now acts like a small router: it shares its Internet connection with the connected devices, and together they form a **PAN**. Notice that the connection drops when you walk too far away.

### 10.3.2 Local Area Network (LAN)

A **LAN** connects computers and devices in a **limited area** such as a room, a floor, a building or a campus. It can be extended up to about **1 km**.

- Devices are linked by Ethernet cables (twisted pair), fibre or Wi-Fi, usually through a switch or hub.
- LANs are **fast**: from **10 Mbps** (Ethernet) up to **1000 Mbps** (Gigabit Ethernet), and higher in modern networks.
- A LAN is usually **owned and managed by one organisation** (a school, an office, a home).
- A LAN using Wi-Fi is called a **Wireless LAN (WLAN)**.
- Examples: a school computer lab, an office network, a home Wi-Fi network.

### 10.3.3 Metropolitan Area Network (MAN)

A **MAN** is an extended form of LAN that covers a **city or town**, typically up to about **30–40 km**.

- Examples: the **cable TV network** of a city and **cable broadband** Internet supplied by a local operator; a network linking all the branches of a college or bank in one city.
- A MAN is often formed by joining several LANs of the same city.

### 10.3.4 Wide Area Network (WAN)

A **WAN** connects computers, LANs and MANs that are spread over a **large area**: across a country, several countries or the whole world.

- Long distances are covered using telephone lines, optical fibre cables (including undersea cables) and satellite links.
- Examples: the network linking all branches of a bank across India, the railway reservation network, and the **Internet, which is the largest WAN**.
- WANs are usually not owned by a single organisation; they use links leased from telecom companies.

### Is a bank's network a LAN, MAN or WAN?

It is a combination. Inside each branch the computers form a **LAN**. Branches of the bank in one city may be joined into a **MAN**. All branches and ATMs across the country are linked to the bank's central data centre, which makes the whole system a **WAN**. Because the bank's network spans the country, we call it a WAN.

### Comparison of network types

| Feature | PAN | LAN | MAN | WAN |
|---|---|---|---|---|
| Area covered | About 10 m around one person | Room, building or campus (up to about 1 km) | A city or town (up to about 30–40 km) | Country, continents, the world |
| Typical media | USB, Bluetooth, infrared | Ethernet cable, Wi-Fi, fibre | Fibre, cable, wireless links | Fibre, telephone lines, satellite, microwave |
| Speed | Low to moderate | High | Moderate to high | Lower than LAN (varies) |
| Ownership | One person | One organisation | One organisation or a city operator | Many organisations / telecom companies |
| Set-up cost | Very low | Low | Moderate | High |
| Example | Phone + earbuds | School lab | City cable TV network | The Internet |

## 10.4 Network Devices

Special hardware is needed to connect nodes, to carry signals over long distances and to send data to the right place. The devices in the CBSE syllabus are below.

### 10.4.1 Modem

**Modem** stands for **MOdulator–DEModulator**.

- A computer works with **digital** signals (0s and 1s), but some transmission lines, such as telephone lines, carry **analog** signals (continuous waves).
- **Modulation:** at the sending end, the modem converts the computer's digital data into an analog signal suitable for the line.
- **Demodulation:** at the receiving end, a modem converts the analog signal back into digital data for the computer.
- Both ends of the link need a modem.
- A modem may be **internal** (a card fitted inside the computer) or **external** (a separate box connected by cable). The boxes supplied by Internet providers for DSL or cable broadband are modems, often combined with a router.

### 10.4.2 Ethernet Card

An **Ethernet card**, also called a **Network Interface Card (NIC)** or network adapter, is the hardware that connects a computer to a wired network.

- It is fitted inside the computer (on the motherboard or as an add-on card) and has a port into which the network cable plugs, using an RJ45 connector.
- It handles the sending and receiving of data between the computer and the network.
- Every NIC has a unique, permanent **MAC address** given by its manufacturer (see 10.6.1).
- Ethernet cards support speeds from **10 Mbps up to 1 Gbps** (1000 Mbps), and faster cards exist.
- Modern computers usually have the NIC built into the motherboard.

### 10.4.3 RJ45

**RJ45** (**Registered Jack-45**) is an **eight-pin connector** used at the ends of Ethernet (twisted pair) cables. It looks like a larger version of the telephone plug. One end plugs into the computer's Ethernet card and the other into a switch, hub, router or wall socket.

### 10.4.4 Repeater

As a signal travels along a cable it becomes **weaker** (this loss is called attenuation) and picks up noise. Over an Ethernet cable a signal can usually travel about **100 metres** before it becomes too weak.

A **repeater** is a device that **receives a weak signal, regenerates it to its original strength and form, and sends it on**. It is placed in the cable between two nodes that are too far apart. Repeaters are used in wired networks and also in wireless ones (for example Wi-Fi range extenders). A repeater does not read addresses or filter data; it only boosts and cleans up the signal.

### 10.4.5 Hub

A **hub** is a central connecting device with several ports, used to connect many computers in a LAN (star topology).

- When data arrives on one port, the hub **copies it to all the other ports**, so every connected computer receives it; only the intended computer keeps it, and the others ignore it.
- This is called **broadcasting**. It wastes bandwidth and gives poor privacy.
- If two computers send at the same time, their signals **collide** and both must re-send.
- Hubs are simple and cheap but are now largely replaced by switches.

### 10.4.6 Switch

A **switch** also connects many computers in a LAN, but it is "intelligent".

- It reads the **destination (MAC) address** in each incoming packet and sends the packet **only to the port where the destination computer is connected**.
- It does not broadcast to everyone (except when it does not yet know where a destination is), so traffic, collisions and privacy problems are reduced.
- It can forward several packets at the same time on different ports.
- It does not forward noisy or corrupted signals; such packets are dropped and the sender is asked to send again.

| Hub | Switch |
|---|---|
| Sends incoming data to all ports | Sends data only to the port of the destination |
| Cannot read addresses | Reads MAC addresses and keeps a table of them |
| More collisions, wastes bandwidth | Fewer collisions, better use of bandwidth |
| Less secure (every node gets every packet) | More secure |
| Cheaper | Costlier |

### 10.4.7 Router

A **router** is a device that connects **two or more different networks** (for example a home LAN and the Internet) and forwards data between them.

- It reads the **IP address** of the destination in each packet and decides the **best route** to send it on, using a routing table.
- It can connect networks that use different technologies. If the next network cannot carry packets as large as the ones arriving, the router can **repackage the data into smaller packets** before sending.
- It can be wired or **wireless**. The Wi-Fi box at home is usually a wireless router (often with a built-in modem and switch), which connects all home devices and shares the Internet connection.

### 10.4.8 Gateway

A **gateway** is the **entry and exit point** of a network: all data coming into or going out of an organisation's network passes through it.

- It connects a local network to an outside network, such as a school's LAN to the Internet, and can connect networks that use **different protocols**, translating between them.
- It keeps track of the addresses of nodes inside the network so that incoming data reaches the right node.
- It is often combined with a **firewall** to block unwanted or harmful traffic.
- A gateway can be software, hardware or both. In a home or small office, the router usually works as the gateway.

### Note: ISP

An **Internet Service Provider (ISP)** is an organisation that gives individuals and organisations access to the Internet, usually for a fee. It provides the connection (broadband cable, fibre, DSL, mobile data) and the equipment such as a modem or router.

### Activity 10.3: ISPs in your area

Make a list of the ISPs available where you live. In most Indian towns this includes the government-owned BSNL, large private telecom companies that offer fibre and mobile data, and local cable broadband operators. For each, note the type of connection (fibre, DSL, cable, mobile 4G/5G) and the speeds offered.

### CBSE syllabus addition: Wi-Fi card

A **Wi-Fi card** (wireless network card or wireless adapter) is a NIC that connects a computer to a network **without a cable**, using radio waves.

- It has a small antenna and talks to a **wireless router or access point** within range.
- It may be internal (built into laptops, phones and tablets) or external (a small USB "dongle" for desktop computers).
- Like an Ethernet card, it has its own MAC address.
- It frees the user from cables, but the speed and reliability depend on distance from the router and on walls and interference.

### Extra: Bridge

A **bridge** joins two segments of the same LAN (or two similar LANs) and, like a switch, forwards a packet to the other side only if the destination is on that side. It is useful for dividing a busy LAN into two parts. A switch can be thought of as a bridge with many ports.

### Summary table of devices

| Device | Main job | Works with |
|---|---|---|
| Modem | Converts digital ↔ analog signals | Telephone/cable lines |
| Ethernet card (NIC) | Connects a computer to a wired network | MAC address, RJ45 port |
| Wi-Fi card | Connects a computer to a wireless network | Radio waves |
| RJ45 | Eight-pin connector at the end of an Ethernet cable | Twisted pair cable |
| Repeater | Regenerates a weak signal | Signal only |
| Hub | Connects nodes; broadcasts to all ports | No addressing |
| Switch | Connects nodes; sends only to the destination port | MAC addresses |
| Router | Connects different networks; chooses routes | IP addresses |
| Gateway | Entry/exit point; joins networks with different protocols | Protocol translation, firewall |

## 10.5 Networking Topologies

The **topology** of a network is the **arrangement (layout) of its nodes and of the links between them**. It decides how much cable is needed, how easy it is to add nodes, and what happens when a link or node fails. The main topologies are mesh, ring, bus, star and tree (hybrid). CBSE names bus, star and tree in the syllabus; mesh and ring are in NCERT and must also be known.

![Bus, star and tree topologies side by side: a single backbone cable with terminators, all nodes wired to one central switch, and a hierarchy of hubs below a root device](diagrams/c12-computer-science/ch07-topologies.svg)

### 10.5.1 Mesh Topology

In a **mesh**, each node is connected **directly to every other node** by its own dedicated link.

- **Advantages:** data can go directly from source to destination, so it is fast and private; there are many alternative paths, so if one link fails, data takes another (very reliable); each link carries only its own traffic.
- **Disadvantages:** a huge amount of cabling and many ports are needed, so it is expensive and hard to install and manage as the network grows.
- **Note (number of links):** in a fully connected mesh of *n* nodes, each node links to (n − 1) others, but each link is shared by two nodes, so the number of links (wires) = **n(n − 1)/2**. For 5 nodes: 5 × 4 / 2 = **10** wires; for 10 nodes: 10 × 9 / 2 = **45** wires.
- Mesh is used where reliability matters most, such as in the backbone of WANs, and in wireless mesh networks.

### 10.5.2 Ring Topology

In a **ring**, each node is connected to **exactly two neighbours**, one on each side, so the nodes form a closed loop.

- Data travels around the ring from node to node until it reaches the destination. Each node passes on (and can regenerate) data meant for others.
- The ring may be **unidirectional** (data moves one way only) or **bidirectional** (both ways).
- **Advantages:** simple to set up; every node gets equal chance to send; less cable than mesh.
- **Disadvantages:** in a unidirectional ring, **failure of one node or one link breaks the whole ring**; adding or removing a node disturbs the network; data for a far node passes through many nodes.

### 10.5.3 Bus Topology

In a **bus**, all nodes are connected to **one main cable**, called the **backbone** or bus, through short drop cables. Both ends of the backbone have **terminators** to absorb the signal so it does not bounce back.

- A node sends data along the backbone in both directions; every node "hears" it, but only the node whose address matches accepts it.
- **Advantages:** needs the least cable of all; cheap and easy to install for small networks; easy to add a node anywhere along the cable.
- **Disadvantages:** if the **backbone cable breaks, the whole network stops**; only one node can send at a time, so the network slows down as nodes increase and collisions grow; faults are hard to locate; the backbone length is limited.
- Failure of a single **node** (computer) does not affect the others, because nodes only "tap" the cable.

### 10.5.4 Star Topology

In a **star**, every node is connected by its **own cable to a central device**, usually a **hub or switch**.

- All data passes through the central device.
- **Advantages:** easy to install and to add or remove a node (just plug a cable into the switch); if one cable or node fails, only that node is affected; faults are easy to find; with a switch, performance is good. Most LANs today use star topology.
- **Disadvantages:** needs more cable than bus; **if the central hub/switch fails, the whole network stops**; the number of nodes is limited by the number of ports on the central device.

### 10.5.5 Tree or Hybrid Topology

A **tree** topology is a **hierarchy** of star networks: a root device connects to several hubs/switches, each of which connects nodes (or more hubs) below it. Because each branch can itself be a star, bus or ring, a tree is a kind of **hybrid** topology (a combination of two or more topologies). The NCERT figure shows four star networks joined by a bus.

- **Advantages:** easy to expand by adding new branches; a fault in one branch affects only that branch; suits organisations with departments or buildings (each block gets its own star). Tree layouts are common in large networks and WANs.
- **Disadvantages:** if the root device or main cable fails, branches lose contact with each other; needs more cable and devices; configuration is more complex.

### Tree vs bus (often asked)

| Bus | Tree |
|---|---|
| All nodes share one linear backbone cable | Nodes are arranged in levels (a hierarchy) below a root |
| No central device | Uses hubs/switches at each level |
| Hard to expand beyond the backbone length | Easy to expand by adding branches |
| Backbone failure stops everything | Failure of one branch affects only that branch (root failure isolates branches) |
| Suitable for small networks | Suitable for large networks spread over blocks |

### What happens when a node goes down?

- **Bus:** the other nodes keep working, since the failed node just stops listening; but a break in the backbone cable stops all communication.
- **Ring (unidirectional):** data cannot get past the failed node, so the whole ring stops until the node is repaired or bypassed. A bidirectional ring can send the other way round.
- **Star:** only that node is cut off. Failure of the central device stops everything.
- **Mesh:** no effect on others; data simply avoids the failed node.

### Comparison of topologies

| Feature | Mesh | Ring | Bus | Star | Tree |
|---|---|---|---|---|---|
| Layout | Every node linked to every other | Closed loop | Single backbone | All to a central device | Hierarchy of stars |
| Cable needed | Most | Low | Least | More than bus | Most after mesh |
| Effect of one cable/node failure | Almost none | Whole ring (unidirectional) | Node: none; backbone: whole network | Only that node | Only that branch |
| Central point of failure | None | None | Backbone | Hub/switch | Root device |
| Adding a node | Difficult | Disturbs ring | Easy (small networks) | Easy | Easy |
| Fault finding | Difficult (many links) | Moderate | Difficult | Easy | Moderate |

## 10.6 Identifying Nodes in a Networked Communication

For data to reach the correct device, every node needs an address, just as every house needs a postal address. Each node has two kinds of address: a **physical (MAC) address** and a **logical (IP) address**.

### 10.6.1 MAC Address

**MAC** stands for **Media Access Control**. The MAC address is a **unique, permanent physical address** written into the network card (NIC) by its manufacturer at the time of making. It is also called the physical address or hardware address.

- It is **48 bits (6 bytes)** long, written as **12 hexadecimal digits**, usually in six pairs separated by colons or hyphens, for example `3C:52:82:1A:F4:07`.
- The **first 24 bits (first 3 bytes, here 3C:52:82)** are the **Organisationally Unique Identifier (OUI)**, which identifies the **manufacturer** of the card.
- The **last 24 bits (last 3 bytes, here 1A:F4:07)** are the card's own **serial number**, given by the manufacturer.
- Because no two cards share the same MAC address, it identifies a device uniquely on a LAN; switches use MAC addresses to deliver packets to the right port.
- The MAC address of a card does not change when the computer is moved to another network.
- A computer with several network cards (Ethernet and Wi-Fi) has a separate MAC address for each card.

Number of possible MAC addresses = 2^48 = 281,474,976,710,656 (about 281 trillion).

### Activity 10.4: Find the MAC address of your computer

- **Windows:** open Command Prompt and type `ipconfig /all`. Each adapter shows a line "Physical Address", for example `3C-52-82-1A-F4-07`.
- **Linux:** type `ip link` (or `ifconfig` on older systems); the address follows the word `link/ether`.
- **Smartphone:** Settings → About phone → Status (or Wi-Fi settings) shows the "Wi-Fi MAC address".

### Do mobile phones have a MAC address? How is it different from IMEI?

Yes. A smartphone has network cards for **Wi-Fi and Bluetooth**, and each has a MAC address used when the phone joins a Wi-Fi network or pairs over Bluetooth. (Many phones now show a "randomised" MAC to Wi-Fi networks for privacy.)

The **IMEI (International Mobile Equipment Identity)** is a different thing: a **15-digit number** that identifies the **phone handset itself on the mobile (cellular) network**. The mobile operator uses the IMEI to identify a handset, for example to block a stolen phone. In short, the MAC address identifies a **network interface card** on a LAN or Wi-Fi network; the IMEI identifies the **mobile phone** on the cellular network. You can see the IMEI by dialling `*#06#`.

### 10.6.2 IP Address

**IP** stands for **Internet Protocol**. An **IP address** is a **logical address** given to each node on a network that uses the Internet Protocol. It identifies the node and also tells which network it belongs to, so routers can route packets towards it.

Unlike a MAC address, an IP address **can change**: when a laptop moves from the school network to the home network, it gets a new IP address from the new network (often automatically). An IP address given automatically each time is a **dynamic** address; one fixed by hand is a **static** address.

**IPv4 (IP version 4)**

- A **32-bit** address, written as **four numbers separated by dots** (dotted decimal notation), for example `192.168.0.178`.
- Each number stands for **8 bits (one octet)**, so each must be between **0 and 255**.
- Total IPv4 addresses possible = 2^32 = 4,294,967,296 (about 4.3 billion). With billions of devices online, these have nearly run out.

Example in binary: `192.168.0.178` = `11000000.10101000.00000000.10110010`.

**IPv6 (IP version 6)**

- Introduced because IPv4 addresses were running out.
- A **128-bit** address, written as **eight groups of four hexadecimal digits separated by colons**, for example `2001:CDBA:0000:0000:0000:0000:3257:9652`.
- Leading zeros in a group can be dropped, and one run of all-zero groups can be replaced by `::`, so the address above can also be written as `2001:CDBA::3257:9652`.
- Total IPv6 addresses = 2^128, about 3.4 × 10^38, enough for every device that could ever be made.

### Worked example: valid or invalid IPv4?

| Address | Valid? | Reason |
|---|---|---|
| 10.0.0.1 | Valid | Four numbers, each 0–255 |
| 172.16.254.300 | Invalid | 300 is greater than 255 |
| 192.168.1 | Invalid | Only three numbers; IPv4 needs four |
| 255.255.255.0 | Valid | Each number is within 0–255 |
| 192.168.01.-5 | Invalid | Negative numbers are not allowed |

### MAC address vs IP address

| MAC address | IP address |
|---|---|
| Physical (hardware) address | Logical (software) address |
| Burnt into the NIC by the manufacturer | Assigned by the network (or the user/ISP) |
| Permanent; does not change when the device moves | Can change when the device moves to another network |
| 48 bits, 12 hex digits, e.g. 3C:52:82:1A:F4:07 | IPv4: 32 bits, e.g. 192.168.0.178; IPv6: 128 bits |
| Used to deliver data within a local network (by switches) | Used to route data between networks across the Internet (by routers) |
| Identifies the manufacturer (OUI) and the card | Identifies the network and the host within it |

## 10.7 Internet, Web and the Internet of Things

**The Internet** is the worldwide **network of networks**: millions of private, public, academic, business and government networks joined together using the TCP/IP protocols. It is the **infrastructure** (cables, devices, rules) that lets any connected device exchange data with any other. Many services run on top of it: the World Wide Web, e-mail, file transfer, video calling, online games, and so on.

### 10.7.1 The World Wide Web (WWW)

The **World Wide Web** (WWW, or simply the **web**) is a huge **collection of interlinked web pages and other resources** (text, images, audio, video) stored on computers around the world and accessed over the Internet using a web browser. Pages are connected by **hyperlinks**: clicking a link takes you to another page, which may be on a computer in another country.

The web was invented by **Tim Berners-Lee** at CERN (the European research organisation near Geneva) in **1990**. He developed the three basic technologies on which the web still works:

**1. HTML (HyperText Markup Language)**
The language used to **create web pages**. It uses **predefined tags** such as `<h1>`, `<p>`, `<img>` and `<a>` to tell the browser how to structure and display the content: what is a heading, a paragraph, an image or a link. HTML describes how data is *presented*; it is not a programming language.

**2. URI (Uniform Resource Identifier)**
A **unique address that identifies a resource** (a web page, an image, a file) on the web. The most common kind of URI is the **URL (Uniform Resource Locator)**, which not only names the resource but also says **where it is and how to get it**. NCERT's examples are the websites `www.mhrd.gov.in` (fetched with the protocol `https`), `www.ncert.nic.in` and `www.airindia.in` (with `http`). In full, a URL is written as the protocol, then the characters `://`, then the rest of the address.

A URL contains more than the domain name. In `http://www.ncert.nic.in/textbook/textbook.htm`:

| Part | Value | Meaning |
|---|---|---|
| Protocol (scheme) | `http` | the rules used to fetch the resource |
| Domain name | `www.ncert.nic.in` | the web server on which the resource is stored |
| Path (with file name) | `/textbook/textbook.htm` | the folder and file on that server |

**3. HTTP (HyperText Transfer Protocol)**
The set of rules by which a **browser (client) requests a web page from a web server and the server sends it back**. When you type a URL or click a link, the browser sends an HTTP request; the server replies with an HTTP response containing the page. (HTTP and its secure version HTTPS are covered in Chapter 8.)

### Internet vs World Wide Web

| Internet | World Wide Web |
|---|---|
| A global network of networks: hardware, cables and protocols | A collection of interlinked web pages and resources |
| Started with ARPANET in 1969 | Invented in 1990 at CERN |
| Infrastructure that carries all kinds of data | One service that runs on the Internet |
| Works with TCP/IP | Works with HTML, URL and HTTP |
| Used for e-mail, file transfer, video calls, the web and more | Used for browsing websites |
| Example: the network your phone joins via mobile data | Example: the NCERT website opened in a browser |

### The Internet of Things (IoT)

The **Internet of Things (IoT)** is a network of everyday **physical objects ("things") that have sensors, software and network connections**, so they can collect data and exchange it with each other or with people over the Internet, often without anyone operating them.

- **Examples:** smart TVs, air conditioners, refrigerators, fans and lights controlled from a phone; drones; connected vehicles; smart door locks; security cameras that send live video to your phone; fitness bands; smart electricity meters.
- The devices may talk to each other directly (for example a sensor switching on a fan when the room is hot) and are often controlled through a smartphone app that acts as the hub.
- IoT helps in home automation, health monitoring, smart cities, agriculture (soil-moisture sensors switching on pumps) and traffic management.
- **Concerns:** security of the devices (a weakly protected camera can be hacked), privacy of the data collected, and dependence on the network.

**Activity (IoT for road safety):** Sensors and connectivity can help prevent road accidents. For example: a car's sensors detect a vehicle too close in front and apply the brakes or warn the driver; a drowsiness sensor sounds an alarm when the driver's eyes close for too long; connected traffic signals adjust timings by sensing traffic; after an accident, a crash sensor automatically sends the vehicle's location to emergency services.

## 10.8 Domain Name System

Every web server has an IP address, such as `164.100.60.233`. People find numbers hard to remember, so each website is given an easy name called a **domain name**, such as `ncert.nic.in` (with the web server often called `www.ncert.nic.in`). Computers, however, still need the IP address to send packets.

The **Domain Name System (DNS)** is the **system that translates (maps) domain names into their IP addresses**. It works like the contacts list on your phone: you choose a name, and the phone looks up the number. This translation is called **domain name resolution**. DNS is not one computer; it is a **distributed, hierarchical database** spread over many servers across the world. (DNS was introduced in 1983, as the timeline in 10.2 shows.)

### 10.8.1 DNS Server

A **DNS server** (name server) is a computer that **stores domain names with their IP addresses and answers requests to resolve them**. When asked "what is the IP address of this domain?", it either answers from its own records or passes the question to other DNS servers that know.

**Root servers:** at the top of the DNS hierarchy are the **root name servers**. There are **13** root server addresses, named by the letters **A to M** (written like `a.root-servers.net`). NCERT notes that 10 of them were in the USA and one each in London, Stockholm and Japan; each is in fact copied at many sites worldwide. The list of root servers is maintained by **IANA** (Internet Assigned Numbers Authority).

### How a domain name is resolved

![A browser asks a DNS server for the IP address of www.ncert.nic.in, receives 164.100.60.233, then sends an HTTP request to the web server at that address and gets the page back](diagrams/c12-computer-science/ch07-dns-resolution.svg)

The NCERT example follows these steps:

1. The user types the URL `www.ncert.nic.in` in the address bar of the browser.
2. The browser cannot use a name to send packets, so it sends a query to a **DNS server**, asking for the IP address of `www.ncert.nic.in`.
3. The DNS server finds the matching IP address (`164.100.60.233`) and sends it back to the browser.
4. The browser now sends an **HTTP request** to the web server at `164.100.60.233`.
5. The web server sends the requested page, which the browser displays.

**Behind step 3 (the hierarchy).** If the nearby DNS server (usually run by your ISP) does not already know the answer, it works down the hierarchy, reading the name from right to left:

- it asks a **root server**, which says which servers handle the top-level domain `.in`;
- it asks a **`.in` server**, which points to the servers responsible for `nic.in`;
- it asks the **authoritative server for `nic.in`/`ncert.nic.in`**, which gives the actual IP address.

The answer is then **cached** (stored for some time) by the DNS server and by your computer, so the next request for the same site is answered at once.

## CBSE syllabus addition: Introduction to web services

**Web services** are the services that let us publish and use information on the web: the WWW itself, the languages used to write web content (HTML, XML), the naming system (domain names, URLs), and the software and machines that serve and show pages (web servers, browsers, hosting). The WWW, HTML, URL and HTTP were introduced in 10.7; the remaining topics follow.

### HTML and XML

**HTML (HyperText Markup Language)** describes the **structure and appearance** of a web page using a fixed set of tags. Example:

```
<html>
  <head><title>My School</title></head>
  <body>
    <h1>Welcome to Vidya Niketan</h1>
    <p>Admissions are open for Class XI.</p>
    <a href="admission.html">Apply here</a>
  </body>
</html>
```

The browser shows "Welcome to Vidya Niketan" as a large heading, then a paragraph, then a clickable link.

**XML (eXtensible Markup Language)** is a markup language designed to **store and carry data** in a form that both people and programs can read. It has **no predefined tags**: the user invents tags that describe the data. Example:

```
<?xml version="1.0"?>
<student>
  <rollno>12</rollno>
  <name>Ananya</name>
  <class>XII-A</class>
  <marks>91</marks>
</student>
```

This file does not say how to display anything; it only describes what each piece of data is.

| Basis | HTML | XML |
|---|---|---|
| Full form | HyperText Markup Language | eXtensible Markup Language |
| Purpose | To display data (how a page looks) | To store and transport data (what the data is) |
| Tags | Predefined (`<p>`, `<h1>`, `<table>` ...) | User-defined (any meaningful name) |
| Case sensitivity | Not case-sensitive (`<P>` = `<p>`) | Case-sensitive (`<Name>` ≠ `<name>`) |
| Closing tags | Some tags may be left unclosed (`<br>`, often `<p>`) | Every opened tag must be closed |
| Errors | Browser tolerates small errors and still shows the page | A file with an error is not accepted (must be well-formed) |
| White space | Extra spaces are ignored | White space can be preserved |
| Nature | Presentation language | Data-description language |

### Domain names

A **domain name** is the human-readable name of a computer (usually a web server) on the Internet, such as `ncert.nic.in` or `www.cbse.gov.in`. It is made of labels separated by dots and is read **from right to left**, from the most general to the most specific:

`www . ncert . nic . in`
- `in` → **top-level domain (TLD)**: here the country code for India
- `nic` → **second-level domain**: the organisation (National Informatics Centre)
- `ncert` → a **sub-domain** under `nic.in`
- `www` → the name of the web server (host)

**Top-level domains** are of two main kinds:

| Generic TLDs (gTLD) | Meaning | Country-code TLDs (ccTLD) | Country |
|---|---|---|---|
| .com | commercial organisations | .in | India |
| .org | non-profit organisations | .uk | United Kingdom |
| .net | network service providers | .au | Australia |
| .edu | educational institutions (mainly USA) | .jp | Japan |
| .gov | government bodies (USA) | .ca | Canada |
| .mil | US military | .cn | China |

Many countries also use second-level labels under their ccTLD, for example in India `.gov.in` (government), `.ac.in` (academic institutions), `.co.in` (companies), `.nic.in`, `.edu.in` and `.res.in` (research).

A domain name must be **registered** (for a fee, for a period such as one year) with a domain name registrar before it can be used; no two organisations can have the same domain name.

### URL in detail

A **URL (Uniform Resource Locator)** is the complete address of a resource on the web. General form:

`protocol://domain-name/path/file-name`

Example (an invented address): `https://www.vidyaniketan.edu.in/notes/class12/syllabus.html`

| Part | Example |
|---|---|
| Protocol | `https` |
| Host name / sub-domain | `www` |
| Domain name | `vidyaniketan.edu.in` |
| Path (folders) | `/notes/class12/` |
| File name | `syllabus.html` |

- **Absolute URL:** the full address including protocol and domain, e.g. `https://www.vidyaniketan.edu.in/books/list.html`. It works from anywhere.
- **Relative URL:** only the part after the current location, e.g. `books/list.html`, used for links between pages of the same website.
- **Domain name vs URL:** the domain name (`vidyaniketan.edu.in`) is only one part of the URL; the URL also gives the protocol and the exact path to a particular resource.

### Website and web page

- A **web page** is a single document on the web, written in HTML, that can contain text, images, audio, video and links. It is opened in a browser through its URL.
- A **website** is a **collection of related web pages** under one domain name, linked together and stored on a web server, for example a school's website with pages for admissions, results and contact details.
- The first page that opens when you visit a website is its **home page**.

| Static web page | Dynamic web page |
|---|---|
| Content is fixed; it shows the same thing to every visitor every time | Content is created when requested, and may differ by user, time or input |
| Written in HTML (and CSS) only | Uses server-side programs (e.g. PHP, Python, JSP) and often a database, plus client-side scripts |
| To change content, the HTML file must be edited by hand | Content changes automatically from the database |
| Quick to load and cheap to build | Takes more time and effort to build |
| Example: a school's "About us" page | Example: a results page showing your marks after you enter your roll number; a shopping site's cart |

### Web browser

A **web browser** is **application software used to find, request, display and navigate web pages**. It sends HTTP/HTTPS requests to web servers, receives HTML and other files, and **renders** them as the page you see.

- **Examples:** Google Chrome, Mozilla Firefox, Microsoft Edge, Apple Safari, Opera.
- **Common features:** address bar (to type URLs), back/forward/refresh buttons, tabs (several pages in one window), bookmarks/favourites, history, downloads, private (incognito) browsing, settings for privacy and security.
- **Cookies:** small text files that a website stores on your computer through the browser, to remember things like your login or items in your cart.
- **Add-ons / extensions / plug-ins:** small programs added to a browser to give extra features, such as a dictionary or an ad blocker.

### Web server

A **web server** is a **computer (hardware) together with software that stores websites and delivers web pages to clients on request**. When a browser sends an HTTP request for a page, the web server finds the file (or runs a program to create a dynamic page) and sends it back as an HTTP response. Web servers are always on and connected to the Internet.

Common web server software: Apache HTTP Server, Nginx, Microsoft IIS.

**Client–server relationship:** the browser is the **client** (it asks), the web server is the **server** (it answers).

### Web hosting

**Web hosting** is the **service of storing a website's files on a web server connected to the Internet so that the website can be reached by anyone, at any time**. Organisations that provide this are called **web hosts** (hosting companies). They provide server space, a fast Internet connection, security and backups, usually for a monthly or yearly fee.

To put a website online: (1) register a domain name, (2) buy a hosting plan, (3) upload the website's files to the host's server, (4) link (point) the domain name to the host's server through DNS.

| Type of hosting | Description |
|---|---|
| Shared hosting | Many websites share one server; cheapest; good for small sites |
| Dedicated hosting | One whole server is rented by one customer; expensive, full control |
| Virtual private server (VPS) | One physical server is divided into separate virtual servers |
| Cloud hosting | The site runs on a group of connected servers; resources grow with demand |

## CBSE case study: designing a network

Almost every CBSE paper has a 4–5 mark question that describes an organisation with several **blocks/wings/buildings**, gives the **distances** between them and the **number of computers** in each, and asks you to plan its network. The questions follow a fixed pattern, so learn the reasoning:

| Question asked | How to answer |
|---|---|
| Most suitable block for the **server** | The block with the **maximum number of computers** (most traffic stays local, less cabling). If counts are close, the most central block. |
| **Cable layout** | Draw blocks as boxes and links as lines with distances. Either a **star** from the server block (each block gets its own direct link: best performance) or a layout with the **minimum total cable length**. State which and why. |
| Where to place a **repeater** | On any cable run **longer than about 100 m** (for twisted pair/Ethernet cable), between those two blocks, according to your layout. |
| Where to place a **hub/switch** | In **every block**, to connect the computers of that block (switch preferred). |
| Topology | Star inside each block; the campus as a whole is usually a **tree/star**. |
| **Cheap and fast** wired medium within campus | **Ethernet cable (twisted pair)**; **optical fibre** if very high speed or long distance is needed and cost is not a problem. |
| Wireless medium for a **hilly or hard-to-cable** area | **Radio waves**; for long distance with line of sight, **microwave**; between far-off cities with no cable, **satellite**. |
| Type of network | Inside one campus: **LAN**; offices in the same city (a few km apart): **MAN**; offices in different cities/countries: **WAN**. |
| Device to connect campus to the Internet / to block hackers | **Router/modem** (gateway) to connect; **firewall** to protect. |
| Device to connect to a far-off office | **Router** (or modem over a telephone line). |
| Protocol for video calls / voice chat | **VoIP** (Chapter 8). |

### Case 1: Vidya Vihar School

Vidya Vihar School is setting up a network on its campus. It has four blocks:

| Block pair | Distance |
|---|---|
| Admin to Senior | 80 m |
| Admin to Junior | 150 m |
| Admin to Library | 60 m |
| Senior to Junior | 110 m |
| Senior to Library | 120 m |
| Junior to Library | 70 m |

| Block | Number of computers |
|---|---|
| Admin | 25 |
| Senior | 100 |
| Junior | 50 |
| Library | 20 |

The school's head office is in another city about 1,500 km away.

**(a) Most suitable block for the server.**
**Senior block**, because it has the largest number of computers (100). Placing the server there keeps most of the network traffic within that block and reduces cable length and delay.

**(b) Cable layout.**

*Layout 1 (star from the server block):*

```
            Admin
              |
             80 m
              |
Junior --110 m-- SENIOR (server) --120 m-- Library
```

Total cable = 80 + 110 + 120 = **310 m**. Each block has a direct link to the server, so performance is best and one link failing affects only one block.

*Layout 2 (minimum cable length):*

```
SENIOR (server) --80 m-- Admin --60 m-- Library --70 m-- Junior
```

Total cable = 80 + 60 + 70 = **210 m**. Checking: the three shortest links are Admin–Library (60 m), Junior–Library (70 m) and Admin–Senior (80 m), and they already connect all four blocks without a loop, so 210 m is the least possible.

Either is accepted if justified; Layout 1 is usually preferred because the server block is linked directly to every block.

**(c) Where is a repeater needed?**
In Layout 1, the Senior–Junior (110 m) and Senior–Library (120 m) links are longer than 100 m, so a repeater is needed on **each of those two links**. In Layout 2 every link is 80 m or less, so **no repeater** is needed.

**(d) Device to connect the computers in each block.**
A **switch** (or hub) in **every block**.

**(e) Type of network to link the campus with the head office.**
**WAN**, because the two are about 1,500 km apart in different cities.

**(f) Topology inside each block and on the campus.**
**Star** inside each block (computers wired to the block's switch); the campus as a whole forms a **star/tree** with the Senior block at the centre.

**(g) Cheap and fast medium within the campus.**
**Ethernet (twisted pair) cable**, which is cheap, easy to install and gives up to 1 Gbps over short runs. For the links over 100 m one may use optical fibre instead of adding repeaters.

### Case 2: Sunrise Pharma, Chennai

Sunrise Pharma has a campus in Chennai with four wings and an office in Mumbai.

| Wing pair | Distance |
|---|---|
| Production to Research | 50 m |
| Production to Finance | 175 m |
| Production to Store | 90 m |
| Research to Finance | 125 m |
| Research to Store | 220 m |
| Finance to Store | 140 m |

| Wing | Number of computers |
|---|---|
| Production | 150 |
| Research | 45 |
| Finance | 30 |
| Store | 10 |

The Chennai campus and the Mumbai office are about 1,300 km apart. The company also has a sales office 8 km away in Chennai city.

**(a) Server location.** **Production wing** (150 computers, the maximum).

**(b) Cable layout.**

*Star from Production:* Production–Research 50 m, Production–Finance 175 m, Production–Store 90 m. Total = 50 + 175 + 90 = **315 m**.

```
Research --50 m-- PRODUCTION (server) --90 m-- Store
                         |
                       175 m
                         |
                      Finance
```

*Minimum cable:* the shortest links in order are 50 (P–R), 90 (P–S), 125 (R–F), 140 (F–S), 175 (P–F), 220 (R–S). Taking 50, 90 and 125 connects all four wings with no loop: total = 50 + 90 + 125 = **265 m**.

```
Finance --125 m-- Research --50 m-- PRODUCTION (server) --90 m-- Store
```

**(c) Repeater.** Star layout: on the **Production–Finance** link (175 m > 100 m). Minimum-cable layout: on the **Research–Finance** link (125 m > 100 m).

**(d) Hub/switch.** A switch in **each of the four wings**.

**(e) Network types.**
- Inside the Chennai campus: **LAN**.
- Campus to the sales office 8 km away in the same city: **MAN**.
- Chennai to Mumbai (1,300 km): **WAN**.

**(f) Medium suggestions.**
- Inside wings: twisted pair Ethernet cable (cheap).
- Campus to Mumbai with high speed: optical fibre leased line or the Internet through the ISP; if no cable is available, **satellite** link.
- If the Store wing were across a road where digging is not allowed: a **wireless** link (radio waves/Wi-Fi bridge, or microwave with line of sight).

**(g) Protecting the network from outside attacks.** Install a **firewall** at the **gateway** (router) where the campus connects to the Internet.

**(h) Device to connect the campus LAN with the Mumbai office.** A **router** (with a modem if the link is over a telephone line).

## Key terms

| Term | Meaning |
|---|---|
| Computer network | Interconnected computing devices that exchange data and share resources |
| Node | Any device on a network (computer, printer, switch, router ...) |
| Packet | A small unit of data with header information, sent separately over a network |
| ARPANET | Advanced Research Projects Agency Network; first packet-switched network (1969) |
| NSFNET | National Science Foundation Network (1986); high-speed academic backbone |
| PAN / LAN / MAN / WAN | Personal / Local / Metropolitan / Wide Area Network |
| Modem | Modulator–demodulator; converts digital and analog signals |
| NIC | Network Interface Card (Ethernet card) |
| RJ45 | Registered Jack-45; 8-pin connector for Ethernet cable |
| Repeater | Regenerates weak signals |
| Hub / Switch | Central devices of a LAN; hub broadcasts, switch forwards to the right port |
| Router | Connects different networks and routes packets by IP address |
| Gateway | Entry/exit point between a network and outside networks |
| Topology | Layout of nodes and links |
| MAC address | 48-bit physical address of a NIC |
| IP address | Logical address; IPv4 32-bit, IPv6 128-bit |
| ISP | Internet Service Provider |
| WWW | Collection of interlinked web pages accessed over the Internet |
| URL / URI | Address of a web resource / identifier of a resource |
| DNS | Domain Name System; translates domain names to IP addresses |
| IoT | Internet of Things; everyday objects connected to the Internet |
| Web hosting | Service that stores a website on an Internet-connected server |

## Summary / Key points to remember

- A computer network links devices (nodes) to share data and resources; data moves in packets.
- ARPANET (1969) → TCP/IP (1982) → DNS (1983) → NSFNET (1986) → WWW (1990) → Wi-Fi (1997).
- PAN about 10 m; LAN up to about 1 km (10 Mbps–1 Gbps); MAN a city, about 30–40 km; WAN country/world, the Internet being the largest.
- Modem converts digital ↔ analog; NIC connects a computer to the network; RJ45 is an 8-pin connector; a repeater regenerates signals after about 100 m.
- A hub broadcasts to all ports; a switch sends only to the destination port; a router joins different networks using IP addresses; a gateway is the entry/exit point and may translate protocols.
- Topologies: mesh (n(n−1)/2 links), ring, bus (backbone with terminators), star (central hub/switch), tree (hierarchy of stars).
- MAC address: 48 bits, 12 hex digits, permanent, first 24 bits = manufacturer. IP address: logical, can change; IPv4 = 32 bits (4 numbers 0–255), IPv6 = 128 bits (8 hex groups).
- The Internet is the network infrastructure; the WWW is a service on it, built on HTML, URI/URL and HTTP.
- DNS maps domain names to IP addresses; 13 root servers named A to M are at the top of the hierarchy.
- HTML displays data with fixed tags; XML stores and carries data with user-defined tags.
- In a case study: server in the block with most computers; switch in every block; repeater where a cable run exceeds 100 m.

## Common mistakes in the exam

- Writing that a **hub sends data only to the destination**. That is a **switch**; a hub broadcasts to all ports.
- Confusing **router** and **gateway**: a router chooses routes between networks; a gateway is the network's entry/exit point and can join networks using different protocols.
- Saying the **MAC address is 32 bits** or the **IPv4 address is 48 bits**. MAC = 48 bits; IPv4 = 32 bits; IPv6 = 128 bits.
- Writing an IPv4 address with a number above 255, or with fewer than four parts.
- Treating **Internet and WWW as the same**. The web is just one service that runs on the Internet.
- Using "URL" and "domain name" as the same thing. The domain name is only part of a URL.
- In the mesh formula, writing n(n−1) instead of **n(n−1)/2**.
- In case studies: putting the server in the most central block when another block has far more computers; forgetting to justify the layout; suggesting a repeater on a link shorter than 100 m; forgetting a switch for every block.
- Calling a network between two cities a MAN; cities apart = **WAN**.

## NCERT exercise solutions

**1. Expand the following: (a) ARPANET (b) MAC (c) ISP (d) URI**

(a) ARPANET: Advanced Research Projects Agency Network
(b) MAC: Media Access Control
(c) ISP: Internet Service Provider
(d) URI: Uniform Resource Identifier

**2. What do you understand by the term network?**

A network is an interconnected set of two or more computing devices (nodes), linked by wired or wireless media, that can exchange data and share resources such as files, printers and an Internet connection. Data on a network is sent in small packets, and devices such as switches and routers help deliver them. Examples are a school computer lab, a home Wi-Fi network, a mobile phone network and the Internet.

**3. Mention any two main advantages of using a network of computing devices.**

1. **Resource sharing:** hardware (printers, scanners, storage), software and an Internet connection can be shared by all nodes, which saves cost. For example, 40 computers in a lab can share one printer.
2. **Communication and data sharing:** users can exchange messages, files, audio and video quickly through e-mail, chat and video calls, and can work on data stored centrally on a server from any node.

**4. Differentiate between LAN and WAN.**

| LAN | WAN |
|---|---|
| Covers a small area: a room, building or campus (up to about 1 km) | Covers a large area: across a country, continents or the world |
| High data transfer speed (10 Mbps to 1 Gbps or more) | Lower speed compared with LAN |
| Usually owned and managed by one organisation | Uses links of many organisations/telecom companies |
| Cheap to set up and maintain | Expensive to set up |
| Uses Ethernet cable, Wi-Fi | Uses telephone lines, optical fibre, satellite, microwave |
| Fewer errors in transmission | More chances of errors and delays |
| Example: school computer lab | Example: the Internet, a nationwide bank network |

**5. Write down the names of few commonly used networking devices.**

Modem, Ethernet card (NIC), Wi-Fi card, RJ45 connector, repeater, hub, switch, bridge, router and gateway.

**6. Two universities in different States want to transfer information. Which type of network they need to use for this?**

They need a **WAN (Wide Area Network)**, because the two universities are in different States, separated by hundreds of kilometres, which is far beyond the range of a LAN (about 1 km) or a MAN (a city). In practice each university's LAN would be connected to the other through the Internet or a leased high-speed link (for example optical fibre) provided by a telecom company.

**7. Define the term topology. What are the popular network topologies?**

Topology is the arrangement or layout of the nodes of a computer network and of the links connecting them; it shows how devices are physically or logically connected and how data flows between them.

Popular topologies are: **mesh** (every node linked to every other), **ring** (nodes form a closed loop, each linked to two neighbours), **bus** (all nodes on one backbone cable), **star** (all nodes linked to a central hub or switch) and **tree or hybrid** (a hierarchy of star networks, a combination of topologies).

**8. How is tree topology different from bus topology?**

| Bus topology | Tree topology |
|---|---|
| All nodes are attached to a single backbone cable that has terminators at both ends | Nodes are arranged in a hierarchy: a root device connects to hubs/switches, which connect nodes or further hubs |
| No central connecting device | Uses hubs/switches at each level; it is a combination of star networks (hybrid) |
| A break in the backbone stops the whole network | A fault in one branch affects only that branch; failure of the root separates branches |
| Difficult to expand; limited by backbone length and number of nodes | Easy to expand by adding new branches |
| Least cable; suitable for small networks | More cable and devices; suitable for large networks spread over several blocks |
| Only one node can transmit at a time on the shared cable | Each branch can carry its own traffic |

**9. Identify the type of topology from the following:**
**(a) Each node is connected with the help of a single cable.**
**(b) Each node is connected with central switching through independent cables.**

(a) **Bus topology**: all nodes share one single cable (the backbone).
(b) **Star topology**: every node has its own independent cable to a central device (hub or switch).

**10. What do you mean by a modem? Why is it used?**

A modem (MOdulator–DEModulator) is a device that converts digital signals into analog signals and analog signals back into digital signals.

It is used because computers produce and understand only digital data (0s and 1s), while some communication lines, such as ordinary telephone lines, carry analog signals. At the sending end the modem **modulates** the computer's digital data into an analog signal that can travel over the line; at the receiving end another modem **demodulates** the analog signal back into digital data. This allows computers to communicate over telephone or cable lines and to connect to the Internet through an ISP.

**11. Explain the following devices: (a) Switch (b) Repeater (c) Router (d) Gateway (e) NIC**

(a) **Switch:** a networking device with many ports that connects the computers of a LAN, usually in a star topology. It reads the destination MAC address of each incoming packet and forwards the packet only to the port where that computer is connected, so traffic and collisions are reduced. It also drops noisy or corrupted packets. It is more efficient and secure than a hub.

(b) **Repeater:** a device that regenerates a signal that has become weak after travelling a long distance (about 100 m on an Ethernet cable). It receives the weak signal, restores it to its original strength and form, and sends it on, so the network can be extended over a longer distance. It does not examine addresses.

(c) **Router:** a device that connects two or more different networks (for example a LAN and the Internet). It reads the destination IP address of each packet and forwards it by the best available route. If the next network handles smaller packets, it can repackage the data into smaller packets. A wireless router also lets devices connect through Wi-Fi.

(d) **Gateway:** the entry and exit point of a network. All data entering or leaving an organisation's network passes through it. It can connect networks that use different protocols by translating between them, keeps track of the internal addresses so incoming data reaches the right node, and is often combined with a firewall. It may be hardware, software or both; in homes, the router usually acts as the gateway.

(e) **NIC (Network Interface Card):** also called an Ethernet card or network adapter, it is the hardware fitted in a computer that connects it to the network. It has a port for the network cable (with an RJ45 connector) or an antenna for wireless networks, sends and receives data, and carries a unique 48-bit MAC address set by the manufacturer. Speeds range from 10 Mbps to 1 Gbps or more.

**12. Draw a network layout of star topology and bus topology connecting five computers.**

Star topology: five computers, each with its own cable to a central switch.

```
        PC1         PC2
          \         /
           \       /
   PC5 ---- [SWITCH] ---- PC3
               |
               |
              PC4
```

Bus topology: five computers tapped onto one backbone cable, with a terminator (T) at each end.

```
     PC1       PC2       PC3
      |         |         |
 T==========================================T
           |         |
          PC4       PC5
```

In the star, failure of one cable affects only that computer, but failure of the switch stops all; in the bus, failure of the backbone stops all, but a failed computer does not affect the others. (The topology diagram earlier in this chapter shows both layouts.)

**13. What is the significance of MAC address?**

The MAC (Media Access Control) address is a unique, permanent 48-bit physical address burnt into every network interface card by its manufacturer. Its significance:

- It **uniquely identifies a device** on a local network; no two NICs in the world are meant to have the same MAC address.
- Switches use it to **deliver data to the correct computer** within a LAN.
- Its first 24 bits (OUI) identify the **manufacturer** and the last 24 bits identify the particular card.
- Because it does not change when the device moves, it can be used to **allow or block particular devices** on a network (MAC filtering on a Wi-Fi router) and to keep track of devices.

**14. How is IP address different from MAC address? Discuss briefly.**

| IP address | MAC address |
|---|---|
| Logical address given to a node by the network (or ISP/administrator) | Physical address burnt into the NIC by the manufacturer |
| Can change when the device joins a different network | Permanent; stays the same wherever the device goes |
| IPv4: 32 bits (e.g. 192.168.0.178); IPv6: 128 bits | 48 bits, written as 12 hex digits (e.g. 3C:52:82:1A:F4:07) |
| Used by routers to send data between networks across the Internet | Used by switches to deliver data within a local network |
| Shows the network and host to which the device belongs | Shows the manufacturer and the serial number of the card |

Both are needed: the IP address takes the packet to the right network, and the MAC address delivers it to the exact device inside that network.

**15. What is DNS? What is a DNS server?**

**DNS (Domain Name System)** is the system that translates human-readable domain names (such as `www.ncert.nic.in`) into the numeric IP addresses (such as `164.100.60.233`) that computers use to locate each other. It is a hierarchical, distributed database spread over servers all over the world, with 13 root servers (A to M) at the top.

A **DNS server** (name server) is a computer that stores domain names with their matching IP addresses and answers queries from clients. When a user types a URL, the browser asks a DNS server for the IP address; the DNS server returns it (from its records or by asking higher-level servers), and the browser then contacts the web server at that IP address.

**16. Sahil, a Class X student, has just started understanding the basics of Internet and web technologies. He is a bit confused in between the terms "World Wide Web" and "Internet". Help him in understanding both the terms with the help of suitable examples of each.**

Sahil, the **Internet** is the huge worldwide **network of networks**: the computers, cables, routers, satellites and the TCP/IP rules that connect millions of networks together. It is the "road system" that carries all kinds of data. Examples of using the Internet: sending an e-mail, making a WhatsApp video call, playing an online game, transferring a file by FTP. None of these needs a web page.

The **World Wide Web** is one **service that runs on the Internet**: a collection of web pages and resources, linked by hyperlinks and opened in a web browser using URLs and HTTP. It was invented in 1990 by Tim Berners-Lee. Examples: opening the NCERT website in a browser, reading a news site, clicking a link on Wikipedia to jump to another page.

So the Internet is the infrastructure and the web is one of the things that travel on it, like a bus service using a road network. The Internet can exist without the web (e-mail, video calls), but the web cannot exist without the Internet.

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** A school lab has 30 computers connected through a hub. Students complain that the network becomes slow when many of them download files together. Explain why, and suggest a better device.

::: solve
Step: A hub copies every incoming packet to all its other ports, so each of the 30 computers receives every packet, even those meant for others.
Step: All computers share the same capacity, and when two send together their signals collide and must be re-sent, which wastes more time.
Step: With many students downloading at once, traffic and collisions grow sharply, so everyone experiences a slow network.
Step: A switch reads the destination MAC address and sends each packet only to the right port, and can carry several conversations at once.
Answer: The slowness comes from the hub's broadcasting. A hub has no idea which computer a packet is meant for, so it sends every packet out on all ports. All 30 computers therefore share the same bandwidth, and whenever two computers transmit together their signals collide and must be sent again. When many students download together, this traffic and the repeated collisions slow everyone down. Replacing the hub with a switch solves the problem: a switch learns the MAC address on each port and forwards a packet only to its destination, so different pairs of computers can communicate at the same time, with fewer collisions and better security.
:::

**Q2.** A laptop shows the MAC address 3C:52:82:1A:F4:07 and the IP address 192.168.1.15 at school. At home it shows IP address 192.168.0.104. Explain why one address changed and the other did not.

::: solve
Step: The MAC address is a physical address burnt into the laptop's network card by the manufacturer; it belongs to the card itself.
Step: So it stays 3C:52:82:1A:F4:07 wherever the laptop goes; its first three bytes identify the maker of the card.
Step: The IP address is a logical address handed out by the network the laptop joins, usually automatically by the router.
Step: The school network and the home network each gave an address from their own range, so the IP address changed.
Answer: The two addresses have different natures. The MAC address 3C:52:82:1A:F4:07 is a 48-bit physical address that the manufacturer writes into the network card, so it is permanent and travels with the laptop; switches use it to deliver data within a local network. The IP address is a 32-bit logical address assigned by whichever network the laptop is connected to. At school the school's router gave it 192.168.1.15; at home the home router gave it 192.168.0.104. Because the IP address depends on the network (and helps routers find that network), it changes when the device moves, while the MAC address does not.
:::

### Long answer question (5 marks)

**Q3.** A company is choosing a topology for a new office of 12 computers in one building. Compare mesh, bus and star topologies for this office on cable needed, cost, effect of failures and ease of adding computers, and recommend one with reasons. Use calculations where useful.

::: solve
Step: Mesh links every pair: links = n(n − 1)/2 = 12 × 11 / 2 = 66 cables, and each computer needs 11 ports.
Step: Bus uses one backbone cable with 12 short drops; least cable, but a backbone break stops all 12 and only one computer can send at a time.
Step: Star uses 12 cables, one from each computer to a central switch; one cable fault affects only that computer.
Step: Star's weak point is the central switch, which can be kept reliable or backed up; adding a computer just needs a free switch port.
Step: Recommend star with a switch: moderate cable, easy fault-finding, good speed and easy expansion.
Answer: A fully connected mesh of 12 computers would need 12 × 11 / 2 = 66 separate cables, and every computer would need 11 network ports. It would be extremely reliable, since many alternative paths exist, but the cost, wiring effort and difficulty of adding a thirteenth computer (12 more cables) make it unsuitable for an ordinary office.
Answer: A bus would need the least cable: one backbone with terminators and 12 short drop cables. It is cheap, but all computers share one cable, so only one can send at a time and the network slows as traffic grows. A single break in the backbone stops all 12 computers, and such faults are hard to locate. A failed computer, however, does not affect the others.
Answer: A star needs 12 cables, one from each computer to a central switch. If a cable or computer fails, only that computer is affected, and the faulty link is easy to find. A switch forwards each packet only to its destination, so performance is good, and adding a computer means just plugging a cable into a free port. Its single weak point is the switch itself, but switches are reliable and inexpensive to replace or keep as a spare. Therefore a star topology with a switch is the best choice for this office.
:::

## Practice questions

1. (1 mark) Which device is known as the entry and exit point of a network?
2. (1 mark) How many bits are there in an IPv6 address?
3. (1 mark) Expand NSFNET.
4. (2 marks) Write two differences between a hub and a switch.
5. (2 marks) Identify which of the following are valid IPv4 addresses: (i) 120.45.256.10 (ii) 10.10.10.10 (iii) 192.168.0 (iv) 0.0.0.0
6. (2 marks) How many cables are needed to connect 8 computers in a fully connected mesh? Show the working.
7. (2 marks) Give two differences between HTML and XML.
8. (3 marks) Identify the protocol, domain name, top-level domain and path in the URL `https://www.example.edu.in/admissions/form.html`.
9. (3 marks) Differentiate between a static and a dynamic web page with one example each.
10. (3 marks) Explain how a browser finds the web server when a user types a domain name in the address bar.
11. (5 marks, case-based) Green Valley Public School has four blocks: Admin (20 computers), Science (60), Commerce (35) and Sports (5). Distances: Admin–Science 90 m, Admin–Commerce 70 m, Admin–Sports 140 m, Science–Commerce 60 m, Science–Sports 200 m, Commerce–Sports 110 m. (a) Suggest the server block. (b) Draw a star cable layout from the server block and give its total length. (c) Where are repeaters needed in this layout? (d) Which device should be placed in each block? (e) The school wants to link with its sister school in another state. Which type of network is this?
12. (4 marks, case-based) Riya says that the Internet and the web started in the same year and are the same thing. Using the evolution timeline, correct her in two points and give two examples of Internet services other than the web.

### Answers

1. Gateway.
2. 128 bits.
3. National Science Foundation Network.
4. (i) A hub sends incoming data to all ports (broadcast), while a switch sends it only to the port of the destination computer. (ii) A hub cannot read addresses, while a switch reads MAC addresses and keeps a table of them; so a switch causes fewer collisions and is more secure, though costlier.
5. (i) Invalid, 256 is more than 255. (ii) Valid. (iii) Invalid, it has only three parts. (iv) Valid in format (each part is 0–255); it is a special address meaning "this network/any address", not given to an ordinary host.
6. Links = n(n − 1)/2 = 8 × 7 / 2 = 56 / 2 = **28 cables**. Each computer also needs 7 ports.
7. (i) HTML is used to display data and has predefined tags; XML is used to store and carry data and has user-defined tags. (ii) HTML is not case-sensitive and tolerates unclosed tags; XML is case-sensitive and every tag must be closed.
8. Protocol: `https`; domain name: `www.example.edu.in` (host `www` in the domain `example.edu.in`); top-level domain: `.in` (country code for India); path: `/admissions/form.html` (folder `admissions`, file `form.html`).
9. A static page shows fixed content, the same for every visitor, written in HTML/CSS and changed only by editing the file; for example a school's "About us" page. A dynamic page is generated when requested, often using server-side programs and a database, so its content can differ by user, time or input; for example a board results page that shows marks after you enter a roll number.
10. The browser cannot use the name directly, so it sends a query to a DNS server (usually the ISP's) asking for the IP address of the domain. If the DNS server does not know it, it asks a root server, which points to the top-level domain server (such as `.in`), which points to the domain's authoritative server, which returns the IP address. The DNS server sends this IP address back to the browser (and caches it). The browser then sends an HTTP/HTTPS request to the web server at that IP address, and the server returns the page.
11. (a) **Science block** (60 computers, the most). (b) Star from Science: Science–Admin 90 m, Science–Commerce 60 m, Science–Sports 200 m; total = 90 + 60 + 200 = **350 m**.
```
Admin --90 m-- SCIENCE (server) --60 m-- Commerce
                     |
                   200 m
                     |
                   Sports
```
(c) Only on the Science–Sports link (200 m > 100 m); the other links are under 100 m. (d) A switch (or hub) in every block. (e) A **WAN**, since the schools are in different states.
12. (i) The Internet grew from ARPANET, which began working in 1969, while the World Wide Web was created only in 1990 at CERN, more than 20 years later. (ii) They are not the same: the Internet is the global network of networks (the infrastructure), and the web is a collection of linked pages that is only one service running on the Internet. Other Internet services: e-mail, video calling/VoIP, file transfer by FTP, online gaming.
