---
title: Data Communication
chapter: 8
summary: Communication and its five components, bandwidth and data transfer rate (with conversions), simplex/half-duplex/full-duplex, circuit and packet switching, wired and wireless transmission media, Bluetooth and Wi-Fi, mobile generations 1G–5G, and the protocols HTTP, FTP, PPP, SMTP and TCP/IP, plus the CBSE additions HTTPS, POP3, TELNET and VoIP. NCERT Class 12 Computer Science, Chapter 11, with every exercise solved.
---
## Chapter coverage

Every part of NCERT Computer Science Class XII, Chapter 11 "Data Communication", in book order, followed by the CBSE topics the chapter does not cover:

- ✅ 11.1 Concept of Communication · Activity 11.1 (types of senders)
- ✅ 11.2 Components of Data Communication · sender · receiver · message · communication media · protocols
- ✅ 11.3 Measuring Capacity of Communication Media · 11.3.1 Bandwidth (note on frequency, Activity 11.2) · 11.3.2 Data Transfer Rate · NCERT's 1024 convention · Example 11.1 · note on MBps vs Mbps · worked conversions
- ✅ 11.4 Types of Data Communication · 11.4.1 Simplex · 11.4.2 Half-duplex · 11.4.3 Full-duplex
- ✅ 11.5 Switching Techniques · 11.5.1 Circuit Switching · 11.5.2 Packet Switching · comparison
- ✅ 11.6 Transmission Media · 11.6.1 Wired: (A) Twisted pair (B) Coaxial cable (C) Optical fibre · note on backbone networks · 11.6.2 Wireless: radio waves, microwaves, infrared · Table 11.1 · propagation of waves · 11.6.3 Wireless Technologies: (A) Bluetooth (B) Wireless LAN
- ✅ 11.7 Mobile Telecommunication Technologies · 1G to 5G · note on VoLTE · Think and Reflect (5G and society)
- ✅ 11.8 Protocol · 11.8.1 Need for Protocols · 11.8.2 HTTP · 11.8.3 FTP · 11.8.4 PPP · 11.8.5 SMTP · Activity 11.3 (other e-mail protocols) · 11.8.6 TCP/IP
- ✅ CBSE syllabus addition: HTTPS · POP3 · TELNET · VoIP (definition, working, advantages and disadvantages)
- ✅ Summary, key terms and common mistakes
- ✅ NCERT exercise solutions (all 13 questions)

> **CBSE 2026-27:** This chapter belongs to **Unit 2: Computer Networks** (10 marks in the 70-mark theory paper, shared with Chapter 7, Computer Networks). From this chapter the syllabus asks for: data communication terminologies (concept of communication; components: sender, receiver, message, communication media, protocols; measuring capacity of communication media: bandwidth and data transfer rate; switching techniques: circuit switching and packet switching); transmission media (wired: twisted pair, co-axial, fibre-optic; wireless: radio waves, microwaves, infrared); and network protocols (HTTP, FTP, PPP, SMTP, TCP/IP, POP3, HTTPS, TELNET, VoIP). Questions are usually 1–3 marks (expansions, differences, conversions, "which medium/protocol") and parts of the 5-mark network case study.

## 11.1 Concept of Communication

**Communication** is the **exchange of information between two or more entities** (people, animals, devices). We communicate by speaking, writing, gestures and signals; the information must reach the other side in a form it can understand.

**Data communication** is the **exchange of data between two or more networked or connected devices** (computers, phones, printers, smart devices) through some transmission medium, such as a cable or radio waves. Examples:

- sending an e-mail, a chat message or a photo;
- a video call between two phones;
- a computer sending a document to a printer;
- a smartwatch sending your step count to your phone;
- a browser downloading a web page from a web server.

Any device that can send or receive data can take part, from a computer to a smart refrigerator.

### Activity 11.1: Types of senders on a network

List devices that can send data over a network: desktop and laptop computers, smartphones and tablets, servers (web, mail, file servers), smartwatches and fitness bands, walkie-talkies, IP cameras and video recorders, sensors in IoT devices (temperature, motion), smart TVs, scanners, and ATMs. Notice that many of them can also act as receivers.

## 11.2 Components of Data Communication

Every data communication needs **five components**:

![The five components: a sender passes a message over a communication medium to a receiver, and both ends follow the same protocols](diagrams/c12-computer-science/ch08-components.svg)

1. **Sender:** the device that **creates and sends** the data. Examples: a computer, a mobile phone, a smartwatch, a walkie-talkie, a video recorder.
2. **Receiver:** the device that **receives** the data. Examples: a computer, a mobile phone, a printer, a laptop, a television. (Most devices can be sender at one moment and receiver the next.)
3. **Message:** the **data or information** being communicated. It can be text, numbers, images, audio, video or a combination (multimedia).
4. **Communication media:** the **path (channel) through which the message travels** from sender to receiver. It can be **wired** (twisted pair cable, telephone cable, Ethernet cable, coaxial/TV cable, optical fibre) or **wireless** (radio waves, microwaves, satellite links, infrared).
5. **Protocols:** the **set of agreed rules** that both sender and receiver follow so that the communication succeeds: how the data is formatted, how fast it is sent, how errors are detected, and so on. Examples: TCP/IP, HTTP, FTP, SMTP. Without a common protocol, two devices may be physically connected yet unable to understand each other, like two people speaking different languages.

**Everyday example:** When Kavya sends a WhatsApp photo to Arjun, Kavya's phone is the **sender**, Arjun's phone is the **receiver**, the photo is the **message**, the mobile network and Wi-Fi (radio waves) and the optical fibre cables of the Internet are the **media**, and TCP/IP and the app's own rules are the **protocols**.

## 11.3 Measuring Capacity of Communication Media

The **capacity** of a channel tells **how much data it can carry in a given time**. It is measured in two ways: **bandwidth** and **data transfer rate**.

### 11.3.1 Bandwidth

**Bandwidth** is the **range of frequencies that a channel (medium) can carry**, that is, the difference between the highest and the lowest frequency it can transmit:

Bandwidth = highest frequency − lowest frequency

It is measured in **hertz (Hz)**. The greater the bandwidth, the more data the channel can carry per second, so a higher bandwidth means a **higher data transfer rate**.

**Note (frequency):** the frequency of a signal is the **number of waves (cycles) passing a point in one second**; its unit is the hertz (1 Hz = 1 cycle per second).

For bandwidth NCERT uses **decimal** multiples:

| Unit | Value |
|---|---|
| 1 KHz (kilohertz) | 1,000 Hz = 10^3 Hz |
| 1 MHz (megahertz) | 1,000 KHz = 10^6 Hz |
| 1 GHz (gigahertz) | 1,000 MHz = 10^9 Hz |
| 1 THz (terahertz) | 1,000 GHz = 10^12 Hz |

**Activity 11.2: Convert 10 MHz into hertz.**
10 MHz = 10 × 10^6 Hz = **10,000,000 Hz** (one crore hertz).

**Worked example.** A channel carries frequencies from 200 KHz to 1.2 MHz. Bandwidth = 1.2 MHz − 200 KHz = 1,200 KHz − 200 KHz = **1,000 KHz = 1 MHz**.

### 11.3.2 Data Transfer Rate

**Data transfer rate** (also called **bit rate** or data rate) is the **number of bits transmitted between sender and receiver per second**. Its unit is **bits per second (bps)**.

NCERT measures data rate in powers of 2 (**1 Kbps = 2^10 bps = 1024 bps**). Use this convention in CBSE answers unless the question clearly uses 1000.

| Unit | In terms of the previous unit | In bits per second |
|---|---|---|
| 1 Kbps (kilobits per second) | 1024 bps | 2^10 = 1,024 bps |
| 1 Mbps (megabits per second) | 1024 Kbps | 2^20 = 1,048,576 bps |
| 1 Gbps (gigabits per second) | 1024 Mbps | 2^30 = 1,073,741,824 bps |
| 1 Tbps (terabits per second) | 1024 Gbps | 2^40 = 1,099,511,627,776 bps |

(Internet providers and equipment makers usually advertise speeds in decimal units, where 1 Mbps = 1,000,000 bps. The difference is small, but in the exam follow the NCERT table above.)

**Note: MBps vs Mbps.** A capital **B** means **bytes** and a small **b** means **bits**. Since 1 byte = 8 bits, **1 MBps (megabyte per second) = 8 Mbps (megabits per second)**. Internet speeds are given in Mbps (bits), while file sizes and download meters often show MB and MBps (bytes).

**Example 11.1 (NCERT).** A user uploads 10 pages every 20 seconds. Each page has 1600 characters, and each character is 8 bits. Find the data transfer rate.

- Bits in one page = 1600 × 8 = 12,800 bits
- Bits in 10 pages = 10 × 12,800 = 128,000 bits
- Data rate = 128,000 bits ÷ 20 s = **6,400 bps**
- In Kbps: 6,400 ÷ 1024 = **6.25 Kbps**

### More worked conversions (NCERT convention)

| Convert | Working | Answer |
|---|---|---|
| 18 Gbps to bps | 18 × 2^30 = 18 × 1,073,741,824 | 19,327,352,832 bps |
| 5 Mbps to bps | 5 × 2^20 = 5 × 1,048,576 | 5,242,880 bps |
| 512 Kbps to bps | 512 × 1024 | 524,288 bps |
| 4096 Kbps to Mbps | 4096 ÷ 1024 | 4 Mbps |
| 3,145,728 bps to Mbps | 3,145,728 ÷ 1,048,576 | 3 Mbps |
| 2 Tbps to bps | 2 × 2^40 = 2 × 1,099,511,627,776 | 2,199,023,255,552 bps |
| 2 MBps to Mbps | 2 × 8 | 16 Mbps |

**Time to transfer a file.** Time = size of the file in bits ÷ data rate in bps. Keep both in the same kind of unit.

- A 40 MB file over an 8 Mbps link: 40 MB = 40 × 8 = 320 Mb; time = 320 ÷ 8 = **40 seconds**.
- A 1 MB photo over a 256 Kbps link: 1 MB = 1024 KB = 1024 × 8 = 8192 Kb; time = 8192 ÷ 256 = **32 seconds**.

## 11.4 Types of Data Communication

Depending on the **direction of data flow** between two devices, communication is of three types.

![Simplex sends only from A to B; half-duplex sends both ways but one direction at a time; full-duplex sends both ways at the same time](diagrams/c12-computer-science/ch08-duplex-modes.svg)

### 11.4.1 Simplex Communication

Data flows **in one direction only**. One device always sends and the other always receives; the receiver can never reply on the same channel.

Examples: data from a **keyboard to the computer**; sound from a **computer to a speaker**; a TV or radio broadcast; a computer sending data to a monitor.

### 11.4.2 Half-duplex Communication

Data can flow **in both directions, but only one direction at a time**. When one device sends, the other can only receive; they take turns. The full capacity of the channel is used by whichever device is sending.

Examples: **walkie-talkies** (you press a button to talk and release it to listen); a single-lane bridge where traffic goes one way at a time.

### 11.4.3 Full-duplex Communication

Data can flow **in both directions at the same time**. Both devices can send and receive simultaneously. The channel capacity is shared between the two directions (or two separate paths are used).

Examples: **mobile and landline telephone calls** (both people can talk and listen together); video calls; a two-lane road.

| Basis | Simplex | Half-duplex | Full-duplex |
|---|---|---|---|
| Direction | One way only | Both ways, one at a time | Both ways at the same time |
| Can the receiver reply? | No | Yes, after the sender stops | Yes, at any time |
| Use of channel | Whole channel in one direction | Whole channel to the current sender | Shared or separate paths for each direction |
| Example | Keyboard to computer, radio broadcast | Walkie-talkie | Telephone call |

## 11.5 Switching Techniques

In a large network, it is impossible to lay a direct cable between every pair of devices. Instead, data passes through intermediate devices called **switches** (or routers) that pass it along towards the destination. The method used to decide how data is sent through these intermediate nodes is called a **switching technique**. NCERT and CBSE cover two: **circuit switching** and **packet switching**.

![Top: circuit switching reserves one path A–S1–S2–B for the whole call. Bottom: in packet switching packets 1, 2 and 3 take different routes through routers and are put back in order at B](diagrams/c12-computer-science/ch08-circuit-vs-packet.svg)

### 11.5.1 Circuit Switching

- Before any data is sent, a **dedicated physical path (circuit)** is set up between the sender and the receiver through a series of switches.
- Once set up, the whole message (all its data) travels along this **same path** in order.
- The path stays **reserved for that communication** until it ends, even during silences, so no one else can use it.
- When communication is over, the circuit is released.
- **Example:** the old **landline telephone call**: when you dialled a number, exchanges connected a continuous circuit between the two phones for the whole call.

**Advantages:** guaranteed, constant speed once connected; data arrives in order with little delay; suits continuous voice.
**Disadvantages:** time is needed to set up the circuit; the link is wasted when no data is flowing; if any link on the path fails, the call is cut; expensive for long connections.

### 11.5.2 Packet Switching

- The message is **broken into small units called packets**. Each packet has a **header** containing the **destination address** (and sender address and a sequence number) and a part of the message.
- **No path is reserved.** Each packet is sent independently; at every router it is forwarded on the best available route at that moment, so **different packets may take different routes**.
- Packets may arrive **out of order**; at the destination they are **reassembled in the correct order** using their sequence numbers.
- A link is occupied only while a packet is actually passing through it, so the **same links are shared** by packets of many users.
- **Example:** the **Internet**: e-mail, web pages, file downloads and video calls all travel as packets.

**Advantages:** efficient use of links (shared among many users); no set-up delay; if one route fails, packets go another way, so it is reliable; cheaper.
**Disadvantages:** packets may be delayed or arrive out of order; extra work to add headers and to reassemble; delays can vary during heavy traffic, which can affect live voice and video.

| Basis | Circuit switching | Packet switching |
|---|---|---|
| Path | A dedicated path is set up before transmission | No dedicated path; each packet is routed independently |
| Route of data | All data follow the same path | Packets may take different paths |
| Order of arrival | Data arrive in order | Packets may arrive out of order and are reassembled |
| Use of link | Reserved for the whole session, even when idle | Used only while a packet passes; shared by many |
| Set-up time | Needed before data can flow | Not needed |
| Effect of a link failure | Connection breaks | Packets are re-routed |
| Efficiency | Wastes capacity | Uses capacity well |
| Example | Traditional telephone network | The Internet |

## 11.6 Transmission Media

A **transmission medium** is anything that carries a signal from the sender to the receiver. Media are of two kinds:

- **Guided (wired) media:** the signal is guided along a **physical path (a cable)**: twisted pair, coaxial cable, optical fibre.
- **Unguided (wireless) media:** the signal travels as **electromagnetic waves through air, water or space**, sent and received by **antennas**: radio waves, microwaves, infrared.

### 11.6.1 Wired Transmission Media

#### (A) Twisted pair cable

- Made of **two insulated copper wires twisted around each other** (in a spiral). Several such pairs are put together inside a plastic outer jacket.
- **Why twisted?** Twisting reduces **electromagnetic interference** from outside and from neighbouring pairs (crosstalk), because the noise affects both wires almost equally and cancels out.
- Two types:
  - **UTP (Unshielded Twisted Pair):** no extra shield; cheap, light and flexible; most common in LANs.
  - **STP (Shielded Twisted Pair):** each pair (or the whole bundle) is wrapped in a metal foil/braid shield, which reduces interference further; costlier and stiffer.
- Used in **telephone lines** and in **LANs** (Ethernet cables with RJ45 connectors).
- **Advantages:** inexpensive; easy to install and handle; enough speed for LANs.
- **Disadvantages:** signal weakens over distance (needs a repeater after about 100 m); more prone to noise than coaxial or fibre; lower bandwidth.

#### (B) Coaxial cable

- Made of a **central copper wire (core)**, surrounded by an **insulating layer**, then an **outer conductor** (usually a copper mesh braid) and finally a **protective plastic cover**. Both conductors share the same axis, hence "co-axial".
- The outer conductor shields the core, so coaxial cable is **better shielded than twisted pair** and suffers less interference.
- It has **higher bandwidth** than twisted pair and can carry **higher frequencies over longer distances**.
- Used for **cable TV** connections and cable broadband, and earlier for LANs.
- **Disadvantages:** thicker, stiffer and costlier than twisted pair; harder to install.

#### (C) Optical fibre

- Carries data as **pulses of light** through a very thin strand of **glass (or plastic)**.
- Structure: the glass **core** in the centre, surrounded by **cladding** (glass of lower refractive index), then a protective **outer jacket (buffer)**.
- Light is sent in by an LED or a laser. Because the cladding has a lower refractive index than the core, light striking the boundary at a large angle is **reflected back into the core (total internal reflection)**, so it zig-zags along the fibre without escaping, even round gentle bends.
- At the receiving end, a light detector converts the light pulses back into electrical signals.

**Advantages:**
- **Very high bandwidth and speed**; can carry huge amounts of data.
- Signals travel **long distances** with very little loss.
- **Immune to electromagnetic noise and interference** (light is not affected by electrical fields), and does not cause interference.
- **Secure**: hard to tap without being detected.
- **Light and thin** compared with copper cables carrying the same data.

**Disadvantages:**
- **Expensive** to buy and install; needs skilled technicians and special equipment to join (splice) fibres.
- **Fragile**: the glass can break if bent sharply.
- It is **unidirectional**: light travels one way in a fibre, so **full-duplex communication needs two fibres**.

**Note (backbone network):** a **backbone** is the high-capacity part of a network that **interconnects different network segments**, providing a path for data between LANs or sub-networks (for example, between the buildings of a campus, or between cities). Optical fibre is the usual choice for backbones because of its high bandwidth.

| Basis | Twisted pair | Coaxial cable | Optical fibre |
|---|---|---|---|
| Signal form | Electrical | Electrical | Light |
| Conductor | Two twisted copper wires | Central copper core with outer mesh | Glass/plastic core with cladding |
| Bandwidth / speed | Lowest | Medium | Highest |
| Distance without repeater | Short (about 100 m in LAN) | Longer | Very long |
| Noise immunity | Low (STP better than UTP) | Better | Immune to electromagnetic noise |
| Cost | Cheapest | Moderate | Most expensive |
| Installation | Easiest | Moderate | Difficult, needs skill |
| Typical use | Telephone lines, LANs | Cable TV | Backbones, undersea and long-distance links |

### 11.6.2 Wireless Transmission Media

In wireless communication, data is sent as **electromagnetic waves** through the air. An **antenna** at the sender sends out the waves and an antenna at the receiver picks them up. Which waves are used depends on their **frequency**, which decides how far they travel, whether they pass through walls and whether sender and receiver must see each other.

#### Radio waves (3 KHz to 1 GHz)

- **Omnidirectional:** they spread in all directions from the sending antenna, so the sending and receiving antennas **need not be aligned**.
- They can **pass through walls** and buildings.
- Frequencies between about **300 KHz and 30 MHz can travel long distances**.
- **Susceptible to interference**: nearby sources using the same frequency can disturb the signal.
- Uses: **AM and FM radio, television broadcast, cordless phones**, and (just above this range) Wi-Fi and Bluetooth.

#### Microwaves (1 GHz to 300 GHz)

- **Unidirectional:** sent in a narrow beam, so the sending and receiving antennas must be **aligned**.
- Travel in straight lines and **cannot pass through solid objects**, so they need **line of sight**: the two antennas must "see" each other.
- Because the Earth is curved, long-distance microwave links use **dish antennas on tall towers or buildings**, with **repeater** towers placed along the way to regenerate the signal.
- Very **high capacity**; used for **point-to-point communication**: long-distance telephone links, **radar**, and **satellite communication**.
- **Satellite link:** a dish at the user's home and a dish at the ISP's hub both send and receive microwaves to a **geostationary satellite**, which relays them; this gives broadband and TV to remote places.

#### Infrared (300 GHz to 400 THz)

- Used for **very short-distance point-to-point** communication.
- **Cannot pass through walls** or other solid objects; usually needs line of sight. This is also an advantage: signals stay inside one room, so there is little interference between rooms and they are hard to intercept from outside.
- Uses: **TV and AC remote controls**, and short-range links between devices such as a phone and a laptop (in older devices).

**Table 11.1 Comparison of wireless media**

| Property | Radio waves | Microwaves | Infrared |
|---|---|---|---|
| Frequency range | 3 KHz – 1 GHz | 1 GHz – 300 GHz | 300 GHz – 400 THz |
| Direction | Omnidirectional | Unidirectional | Unidirectional, short range |
| Pass through walls/solid objects | Yes | No | No |
| Line of sight needed | No | Yes | Yes (in general) |
| Distance | Long (300 KHz – 30 MHz travel far) | Long with towers/satellites | Very short (a room) |
| Interference | Susceptible | Less, narrow beam | Little; confined to the room |
| Capacity | Low to moderate | High | Moderate |
| Uses | AM/FM radio, TV, cordless phones | Radar, satellite, point-to-point links | Remote controls, short-range device links |

#### Propagation of waves

How a wireless signal **propagates (travels)** depends on its frequency:

- **Lower-frequency radio waves** follow the curve of the Earth close to the ground (ground waves), and some frequencies in the 3–30 MHz band are reflected back to Earth by the ionosphere (sky waves). This is why AM and short-wave radio can be heard hundreds or thousands of kilometres away.
- **Higher-frequency waves** (upper VHF/UHF, microwaves) pass through the ionosphere instead of bouncing back, so they travel in **straight lines (line-of-sight propagation)**. To go beyond the horizon they need tall towers, repeaters or satellites.
- **As frequency increases**, waves carry more data but become more directional, travel shorter distances near the ground and are more easily blocked by walls, rain and other objects. Infrared, at the highest frequencies here, cannot even leave a room.
- All electromagnetic waves travel at the speed of light (about 3 × 10^8 m/s in air), and wavelength = speed ÷ frequency, so higher frequency means shorter wavelength.

#### Wired vs wireless media

| Wired (guided) | Wireless (unguided) |
|---|---|
| Signal travels along a physical cable | Signal travels as electromagnetic waves through air/space |
| More reliable and secure; less interference | More open to interference and eavesdropping |
| Higher speeds possible (especially fibre) | Usually lower speed for the same cost |
| Limited mobility; devices must be near a socket | Devices can move freely within range |
| Cables are costly to lay over long or difficult areas (rivers, hills) | Easy to set up in hard-to-cable areas and over long distances |
| Examples: twisted pair, coaxial, optical fibre | Examples: radio waves, microwaves, infrared |

### 11.6.3 Wireless Technologies

#### (A) Bluetooth

- A **short-range wireless technology** for connecting devices close to each other, such as a phone with earbuds, a keyboard, a speaker or a smartwatch. It forms a **PAN**.
- Works in the **2.4 GHz** band, which is unlicensed (no permission needed to use it).
- Range is about **10 metres**; NCERT gives its data rate as **1–2 Mbps** (newer versions are faster).
- Bluetooth devices form a small network called a **piconet**, which works on a **master–slave** basis: one device (the master) controls the communication and can talk to up to **7 active slave** devices, so at most **8 devices are active** at a time. NCERT notes that a network can hold up to 255 devices, of which only 8 can be active at once.

#### (B) Wireless LAN (Wi-Fi)

- A **Wireless LAN (WLAN)** connects devices in a limited area without cables. It follows the **IEEE 802.11** family of standards, popularly called **Wi-Fi**.
- Devices connect to an **access point (AP)**, which is connected to a wired router, switch or hub. Through the access point, wireless devices join the wired LAN and reach the Internet. Home "Wi-Fi routers" combine an access point with a router.
- Wi-Fi uses radio waves (mainly the 2.4 GHz and 5 GHz bands). Indoors its range is typically a few tens of metres, reduced by walls.
- Public Wi-Fi access points in airports, railway stations and cafés are called **hotspots**.
- **Advantages:** mobility, no cabling, easy to add users. **Disadvantages:** lower speed than wired Ethernet, interference, and security risks unless protected with a password and encryption.

## 11.7 Mobile Telecommunication Technologies

Mobile (cellular) networks have changed in **generations** ("G"), each bringing new kinds of service and higher speed.

| Generation | Period (as NCERT gives) | Key features |
|---|---|---|
| **1G** | Around 1982 | **Analog** signals; **voice calls only**; poor voice quality, no security, low capacity |
| **2G** | Around 1991 | **Digital** signals; better voice quality; higher capacity; calls **encrypted**; **SMS** (text) and **MMS** (picture messages); basic data |
| **3G** | Developed in the late 1990s, commercial from about 2001 | Digital **voice and data**; **mobile Internet** access; more capacity and faster data; video calls and web browsing on phones |
| **4G** | After 3G | Much faster than 3G; supports **interactive multimedia, HD video, wireless Internet and mobile broadband**; based on LTE; voice carried as data (VoLTE) |
| **5G** | Described by NCERT as under development; launched in India in 2022 | Speeds of **Gbps**, very low delay (latency); designed for **IoT** and **machine-to-machine (M2M)** communication such as **connected/self-driving vehicles**, smart cities and remote surgery |

**Note (VoLTE):** **Voice over Long-Term Evolution** is a standard for high-speed wireless communication on 4G (LTE) networks that carries **voice calls as data packets** over the 4G network instead of the older circuit-switched voice network. It gives clearer calls, faster call set-up and lets you use data during a call. LTE-based communication also supports IoT devices and wearables.

**Think and Reflect: How can 5G affect society?**
Positive effects: very fast downloads and streaming; reliable remote education and telemedicine in villages; real-time control of machines, drones and robots in factories and farms; smart traffic signals and connected vehicles that cut accidents; better disaster response. Concerns: huge cost of new towers and handsets, a "digital divide" between areas with and without 5G, more devices to secure against cyber-attacks, privacy of the large amounts of data collected, and more electronic waste as old phones are replaced.

## 11.8 Protocol

A **protocol** is a **set of rules** that governs how data is formatted, transmitted, received and checked on a network. Both sender and receiver must follow the **same** protocol for communication to work, just as two people must speak a common language.

### 11.8.1 Need for Protocols

Networks connect devices made by different companies, running different operating systems, at different speeds. Protocols are needed to:

- **Agree on format (syntax):** how the data is arranged, where the header and the addresses go, so the receiver can interpret what arrives.
- **Identify sender and receiver (addressing):** so data reaches the right device on the network.
- **Control the flow:** a fast sender must not overwhelm a slow receiver, so the rate is adjusted (flow control).
- **Detect and correct errors:** check whether data arrived damaged and ask for it to be sent again (error control).
- **Keep order (sequencing):** number packets so they can be put back in order.
- **Handle different devices and networks:** let any two devices talk, whatever their hardware or software.

### 11.8.2 HTTP (HyperText Transfer Protocol)

- **HTTP** is the **main protocol of the World Wide Web**, used to transfer web pages (hypertext) and other web resources between a **web browser (client)** and a **web server**.
- It was developed by **Tim Berners-Lee** and his team at CERN, beginning in **1989**; its standards were later developed with the **IETF** (Internet Engineering Task Force) and the **W3C** (World Wide Web Consortium).
- It is a **request–response (client–server) protocol** that runs over **TCP**: the browser sends an **HTTP request** (for example "GET the NCERT home page"); the server sends back an **HTTP response** containing the page (or an error such as "404 Not Found").
- **Hypertext** is text that contains **links (hyperlinks)** to other text, pages or resources; clicking a link makes the browser send a new HTTP request.
- Extra facts: HTTP is **stateless** (each request is treated independently; websites use cookies to remember users), and normally uses **port 80**.

**Example:** typing `www.ncert.nic.in` and pressing Enter makes the browser send an HTTP request to NCERT's web server, which returns the HTML of the home page; the browser then requests each image and file on that page, also using HTTP.

### 11.8.3 FTP (File Transfer Protocol)

- **FTP** is used to **transfer files between two computers** over a network (TCP/IP), for example uploading a website's files to a web server or downloading files from a file server.
- It follows the **client–server model**: an **FTP client** connects to an **FTP server**.
- Steps: (1) a **control connection** is set up between client and server; (2) the user may need to **log in with a user ID and password** (some servers allow anonymous access); (3) a **separate data connection** is made for each file transfer, while commands continue on the control connection.
- It takes care of differences between systems, such as different **file-naming rules, ways of storing text and data, and directory structures**, so files can move between different kinds of computers.
- Extra facts: FTP uses **port 21** for control and **port 20** for data (in active mode). Plain FTP sends passwords unencrypted.

### 11.8.4 PPP (Point-to-Point Protocol)

- **PPP** is used to set up a **direct, dedicated link between two devices (two nodes)**, for example between a **home computer and an ISP's server over a telephone line using a modem** (dial-up), or between **two routers connected directly**.
- It provides **authentication** of both ends (each side can check the other's identity, for example by user name and password) before data flows.
- It needs both devices to be capable of **duplex** (two-way) communication.
- It sends data frames **in order**, checks for errors, and **asks for re-transmission** of lost or damaged frames.
- It can carry data of different network protocols over the same link.

### 11.8.5 SMTP (Simple Mail Transfer Protocol)

- **SMTP** is the protocol used to **send e-mail**: from the sender's e-mail client to the mail server, and from one mail server to another.
- It is a **"push" protocol**: it pushes mail towards the receiver's mail server. (Reading/downloading mail from the server needs other protocols such as POP3 or IMAP.)
- SMTP works using the **header information** (the recipients' e-mail addresses) and does not look at the content of the message.
- Working: outgoing mail is placed in a **queue** on the sender's mail server. The server connects to each recipient's mail server and delivers the mail; after a successful delivery, that recipient is removed from the list. The receiving server places the mail in the user's **mailbox**, where it waits until the user reads it.
- Extra fact: SMTP normally uses **port 25** between servers.

### Activity 11.3: Other e-mail protocols

| Protocol | Full form | Job |
|---|---|---|
| SMTP | Simple Mail Transfer Protocol | Sending mail and passing it between servers |
| POP3 | Post Office Protocol version 3 | Downloading mail from the server to one device (see below) |
| IMAP | Internet Message Access Protocol | Reading and managing mail while it stays on the server; mail stays in sync on all devices |
| MIME | Multipurpose Internet Mail Extensions | Lets e-mail carry attachments (images, audio, video) and non-English text |

### 11.8.6 TCP/IP (Transmission Control Protocol/Internet Protocol)

**TCP/IP** is the **set (suite) of protocols on which the Internet works**. It follows the **client–server model** and defines how data is broken up, addressed, sent, routed and received. Its two main members have separate roles:

**Role of IP (Internet Protocol):**
- Gives every node a **unique logical address (IP address)**.
- Puts the source and destination IP addresses on every packet.
- Handles **routing**: each packet is sent towards its destination address independently, and **packets may take different routes**.
- IP alone does not guarantee delivery or order.

**Role of TCP (Transmission Control Protocol):**
- At the sender, **breaks the message into packets** and numbers them.
- At the receiver, **reassembles the packets in the correct order** to recreate the original message.
- **Guarantees delivery:** the receiver acknowledges packets; lost or damaged packets are detected and **re-sent**.
- Sets up a connection between the two ends before data flows, and controls the flow of data.

**How they work together:** a 2 MB file is cut into packets by TCP; IP addresses each packet and routers send them by different routes across the Internet; TCP at the receiving end checks that every packet has arrived, asks for any missing ones again, puts them in order and hands the complete file to the application. In short, **IP takes care of addressing and routing; TCP takes care of reliable, ordered delivery**.

## CBSE syllabus addition: HTTPS, POP3, TELNET and VoIP

### HTTPS (HyperText Transfer Protocol Secure)

- **HTTPS** is the **secure version of HTTP**. It works like HTTP, but all data between the browser and the server is **encrypted** using **SSL/TLS** (Secure Sockets Layer / Transport Layer Security).
- Even if someone captures the packets on the way, they see only scrambled data, so passwords, card numbers and personal details stay private. HTTPS also lets the browser **verify the website's identity** through a **digital certificate**, protecting against fake sites.
- A website using it shows `https` at the start of its address and usually a **padlock icon** in the address bar.
- Normally uses **port 443** (HTTP uses port 80).
- Used for online banking, shopping, e-mail, logins and, today, most websites.

| HTTP | HTTPS |
|---|---|
| Data sent as plain text | Data encrypted with SSL/TLS |
| Not secure: can be read if intercepted | Secure: intercepted data cannot be read |
| No verification of the website's identity | Website identity checked with a digital certificate |
| Port 80 | Port 443 |
| Address begins with `http` | Address begins with `https`, padlock shown |

### POP3 (Post Office Protocol version 3)

- **POP3** is used to **receive (retrieve) e-mail**: the e-mail client **downloads the messages from the mail server** to the user's device.
- By default, mails are **deleted from the server after downloading** (most clients have an option to leave a copy), so the mail is then read **offline** on that one device.
- It is a **"pull" protocol**, the counterpart of SMTP: SMTP sends mail to the recipient's server; POP3 fetches it from there to the recipient's computer.
- Normally uses **port 110**.
- Limitation: since mail moves to one device, it is hard to see the same mailbox on many devices; **IMAP** solves this by keeping mail on the server.

### TELNET (Teletype Network)

- **TELNET** is a protocol for **remote login**: it lets a user **log in to a remote computer over a network** and work on it as if sitting at its own terminal, by typing text commands.
- It works on the client–server model: a TELNET client connects to a TELNET server on the remote machine (normally **port 23**); the user enters a user name and password and then runs commands, which are executed on the remote computer, and the output is shown on the user's screen.
- Used to manage servers and network devices such as routers from a distance.
- **Drawback:** everything, including the password, is sent as **plain, unencrypted text**, so it is insecure. It has largely been replaced by **SSH (Secure Shell)**, which encrypts the session.

### VoIP (Voice over Internet Protocol)

**Definition:** **VoIP** is a technology that lets us **make voice calls (and video and multimedia calls) over the Internet or any IP-based network**, instead of the traditional circuit-switched telephone network. Calls on WhatsApp, Google Meet, Zoom or Skype, and office "IP phones", all use VoIP.

**How it works:**
1. The caller's **analog voice** is picked up by a microphone.
2. It is **converted into digital data** and **compressed** (using a codec) to reduce its size.
3. The digital voice is **broken into packets**, which are sent over the Internet using **IP** (packet switching).
4. At the receiver's end the packets are **reassembled**, **decompressed** and **converted back into analog sound** played through the speaker.
5. This happens continuously in **both directions** (full-duplex). Calls can be made from a computer or smartphone app, from a special **IP phone**, or from an ordinary phone connected through an **adapter (ATA)**.

**Advantages:**
- **Low cost:** calls, even international ones, cost little or nothing beyond the Internet charges.
- Carries **voice, video, text and files** together; conference calls and screen sharing are easy.
- **Portability:** the same account works anywhere there is Internet.
- Extra features such as voicemail to e-mail, call recording and caller ID come built in.
- Uses existing data networks, so no separate telephone wiring is needed.

**Disadvantages:**
- Needs a **reliable, high-speed Internet connection**; with low bandwidth, voice breaks up or lags.
- **Latency (delay) and jitter (uneven delay)** and lost packets reduce call quality, because packets may arrive late or out of order.
- **Does not work during a power cut or Internet outage**, unlike a traditional landline.
- **Security risks** such as eavesdropping, hacking and spam calls if the calls are not encrypted.
- Emergency calls may not be traced to the caller's location as reliably as on a landline.

## Key terms

| Term | Meaning |
|---|---|
| Data communication | Exchange of data between connected devices through a medium |
| Sender / Receiver | Device that sends / receives the message |
| Message | The data being communicated |
| Communication media | The channel through which data travels |
| Protocol | Set of rules governing communication |
| Bandwidth | Range of frequencies a channel can carry; measured in Hz |
| Data transfer rate | Bits transmitted per second; measured in bps |
| Simplex / Half-duplex / Full-duplex | One way / both ways in turn / both ways together |
| Circuit switching | Dedicated path set up before communication |
| Packet switching | Message split into packets routed independently |
| Guided / Unguided media | Wired / wireless media |
| Twisted pair, coaxial, optical fibre | The three wired media |
| Radio waves, microwaves, infrared | The three wireless media |
| Bluetooth | Short-range (about 10 m) 2.4 GHz wireless technology; piconet |
| Wi-Fi | Wireless LAN based on IEEE 802.11 |
| 1G–5G | Generations of mobile telecommunication |
| HTTP / HTTPS | Protocol for the web / its encrypted version |
| FTP | File Transfer Protocol |
| PPP | Point-to-Point Protocol |
| SMTP / POP3 | Sending e-mail / downloading e-mail |
| TCP/IP | Protocol suite of the Internet |
| TELNET | Remote login protocol |
| VoIP | Voice over Internet Protocol |

## Summary / Key points to remember

- Data communication needs five components: sender, receiver, message, communication media and protocols.
- Bandwidth = highest frequency − lowest frequency, in Hz (1 KHz = 1000 Hz). Data transfer rate is in bps; NCERT uses 1 Kbps = 1024 bps, 1 Mbps = 2^20 bps, 1 Gbps = 2^30 bps, 1 Tbps = 2^40 bps. 1 byte = 8 bits, so 1 MBps = 8 Mbps.
- Simplex: one way (keyboard). Half-duplex: both ways in turn (walkie-talkie). Full-duplex: both ways together (telephone).
- Circuit switching sets up a dedicated path (old telephone network); packet switching sends independently routed packets that are reassembled at the destination (Internet).
- Wired: twisted pair (cheap, LAN, telephone), coaxial (better shielded, cable TV), optical fibre (light, highest bandwidth, noise-immune, expensive, one-directional).
- Wireless: radio waves 3 KHz–1 GHz (omnidirectional, pass through walls); microwaves 1–300 GHz (line of sight, satellites, radar); infrared 300 GHz–400 THz (very short range, remotes).
- Bluetooth: 2.4 GHz, about 10 m, piconet of a master and up to 7 active slaves. Wi-Fi: IEEE 802.11, access points.
- 1G analog voice; 2G digital voice, SMS; 3G mobile Internet; 4G broadband, HD video; 5G Gbps speeds, IoT, M2M.
- HTTP for the web; FTP for files; PPP for a direct link between two nodes; SMTP sends mail; POP3 downloads mail; TCP splits, orders and guarantees packets while IP addresses and routes them; HTTPS encrypts HTTP; TELNET gives remote login; VoIP carries voice as IP packets.

## Common mistakes in the exam

- Mixing up **bandwidth (Hz)** and **data transfer rate (bps)**.
- Converting with 1000 when NCERT expects 1024 (or not stating the convention used). For bandwidth in Hz, 1000 is correct.
- Confusing **MBps** (bytes) and **Mbps** (bits); forgetting the factor 8.
- Giving walkie-talkie as full-duplex (it is half-duplex) or a telephone as half-duplex (it is full-duplex).
- Writing that in packet switching all packets follow the same path.
- Saying optical fibre carries electrical signals, or that it is cheap.
- Writing that microwaves pass through walls, or that infrared is used for long distances.
- Saying SMTP is used to receive/download e-mail. SMTP sends; POP3/IMAP receive.
- Swapping the roles of TCP and IP: **IP = addressing and routing; TCP = splitting, ordering, guaranteed delivery**.
- Expanding PPP as "Peer to Peer Protocol". It is **Point-to-Point Protocol**.

## NCERT exercise solutions

**1. What is data communication? What are the main components of data communication?**

Data communication is the exchange of data (text, numbers, images, audio, video) between two or more connected devices, such as computers and mobile phones, through a transmission medium.

Its main components are:
1. **Sender:** the device that creates and sends the message (a computer, mobile phone, smartwatch).
2. **Receiver:** the device that receives the message (a computer, printer, mobile phone, TV).
3. **Message:** the data or information to be communicated: text, numbers, images, audio, video or multimedia.
4. **Communication media:** the channel through which the message travels: wired (twisted pair, coaxial, optical fibre) or wireless (radio waves, microwaves, infrared, satellite).
5. **Protocols:** the set of rules agreed by sender and receiver about format, speed, error checking and so on (e.g. TCP/IP, HTTP), without which the devices cannot understand each other.

**2. Which communication mode allows communication in both directions simultaneously?**

**Full-duplex** communication. Both devices can send and receive at the same time, for example two people talking on a mobile or landline telephone.

**3. Among LAN, MAN, and WAN, which has the highest speed and which one can cover the largest area?**

**LAN** has the highest speed (10 Mbps to 1 Gbps or more), because it covers a small area with short, high-quality links owned by one organisation. **WAN** covers the largest area: across countries and continents; the Internet is the largest WAN.

**4. What are three categories of wired media? Explain them.**

The three categories of wired (guided) media are:

(a) **Twisted pair cable:** two insulated copper wires twisted around each other; several pairs are enclosed in a jacket. The twisting reduces electromagnetic interference and crosstalk. It comes as UTP (unshielded) and STP (shielded with foil/braid). It is cheap, light and easy to install, and is used in telephone lines and LANs (with RJ45 connectors), but signals weaken after about 100 m and it is more affected by noise.

(b) **Coaxial cable:** a central copper core, covered by an insulating layer, an outer conductor of copper mesh and a plastic outer cover, all sharing one axis. The outer conductor shields the core, so it has less interference, more bandwidth and can carry higher frequencies over longer distances than twisted pair. It is used for cable TV and cable broadband. It is thicker and costlier than twisted pair.

(c) **Optical fibre:** a thin strand of glass (core) surrounded by cladding and a protective jacket, which carries data as pulses of light from an LED or laser. The light is kept inside the core by total internal reflection at the core–cladding boundary. It has very high bandwidth, low loss over long distances, immunity to electromagnetic noise and good security, so it is used for backbone networks and long-distance links; but it is expensive, fragile, difficult to install and unidirectional (two fibres are needed for full-duplex).

**5. Compare wired and wireless media.**

| Wired (guided) media | Wireless (unguided) media |
|---|---|
| Signal travels through a physical cable (twisted pair, coaxial, optical fibre) | Signal travels as electromagnetic waves through air/space (radio, microwave, infrared) |
| Devices are fixed; little mobility | Devices can move freely within range |
| Less interference, more reliable | More interference from other signals, weather and obstacles |
| More secure; hard to tap | Less secure; signals can be picked up by anyone in range unless encrypted |
| Generally higher speed (optical fibre is fastest) | Generally lower speed for the same cost |
| Laying cables over long distances, rivers or hills is costly and difficult | Easy to set up in difficult terrain and over long distances (towers, satellites) |
| Example: Ethernet LAN in a lab | Example: Wi-Fi, mobile network, TV remote |

**6. Which transmission media carries signals in the form of light?**

**Optical fibre** cable carries signals in the form of light pulses through its glass core.

**7. List out the advantages and disadvantages of optical fiber cable.**

Advantages:
1. Very high bandwidth, so it can carry very large amounts of data at high speed.
2. Signals travel long distances with very little loss, needing fewer repeaters.
3. Immune to electromagnetic interference and noise, since it carries light, not electricity.
4. Secure: difficult to tap without detection.
5. Thin and light compared with copper cables of the same capacity; does not corrode.

Disadvantages:
1. Expensive to buy and to install.
2. Fragile: can break if bent sharply; repairing and joining fibres needs special equipment and skilled people.
3. Unidirectional: light travels only one way, so two fibres are needed for full-duplex communication.

**8. What is the range of frequency for radio waves?**

Radio waves have frequencies from **3 KHz to 1 GHz**.

**9. 18 Gbps is equal to how many Bits per second?**

Using NCERT's convention, 1 Gbps = 1024 Mbps = 1024 × 1024 Kbps = 1024 × 1024 × 1024 bps = 2^30 bps = 1,073,741,824 bps.

So 18 Gbps = 18 × 2^30 bps = 18 × 1,073,741,824 bps = **19,327,352,832 bps**.

(If decimal units are used, 1 Gbps = 10^9 bps, and 18 Gbps = 18,000,000,000 bps = 1.8 × 10^10 bps.)

**10. HTTP stands for?**

HTTP stands for **HyperText Transfer Protocol**.

**11. Write short note on the following: (a) HTTP (b) Bandwidth (c) Bluetooth (d) DNS (e) Data transfer rate**

(a) **HTTP (HyperText Transfer Protocol):** the main protocol of the World Wide Web, developed at CERN under Tim Berners-Lee from 1989. It is a client–server, request–response protocol that runs over TCP. The browser (client) sends an HTTP request for a web page; the web server sends back an HTTP response with the page or an error message. It transfers hypertext (text with links) and other web resources, normally on port 80. Its secure, encrypted form is HTTPS.

(b) **Bandwidth:** the range of frequencies a communication channel can carry, i.e. the difference between its highest and lowest frequencies. It is measured in hertz (Hz), KHz (10^3 Hz), MHz (10^6 Hz), GHz (10^9 Hz) and THz (10^12 Hz). A channel with a higher bandwidth can carry more data per second, so higher bandwidth means a higher data transfer rate. Example: a channel from 500 MHz to 1 GHz has a bandwidth of 500 MHz.

(c) **Bluetooth:** a short-range wireless technology that connects devices such as phones, earbuds, keyboards, speakers and smartwatches within about 10 m, forming a PAN. It uses the unlicensed 2.4 GHz radio band, with a data rate of about 1–2 Mbps (per NCERT). Devices form a piconet in which one master device communicates with up to 7 active slaves, so 8 devices can be active at a time.

(d) **DNS (Domain Name System):** the system that translates human-readable domain names (such as `www.ncert.nic.in`) into the IP addresses (such as `164.100.60.233`) that computers need to locate a server. It is a hierarchical, distributed database held on DNS servers around the world, with 13 root servers (named A to M) at the top. When a URL is typed, the browser asks a DNS server for the IP address and then contacts the web server at that address. (Covered in detail in Chapter 7.)

(e) **Data transfer rate:** the number of bits transmitted between sender and receiver per second, also called the bit rate. Its unit is bits per second (bps); larger units are Kbps, Mbps, Gbps and Tbps, where NCERT takes 1 Kbps = 1024 bps, 1 Mbps = 1024 Kbps, and so on. Example: sending 128,000 bits in 20 s gives 6400 bps = 6.25 Kbps. It depends on the bandwidth of the medium.

**12. What is protocol in data communication? Explain with an example.**

A protocol is a set of rules and conventions that sender and receiver agree to follow during data communication. It decides the format of the data, how devices are addressed, how fast data is sent, how errors are detected and corrected, and in what order packets are put together. Since networked devices may be made by different companies and run different software, a common protocol is what lets them understand each other.

**Example: HTTP.** When a student types `www.ncert.nic.in` in a browser, the browser follows HTTP rules to send a request in a fixed format ("GET this page"). The NCERT web server, which also follows HTTP, understands the request and replies in HTTP's response format with the web page (or a "404 Not Found" message). Underneath, TCP/IP breaks the page into packets, addresses and routes them, and reassembles them in order. Other examples: SMTP for sending e-mail and FTP for transferring files.

**13. A composite signal contains frequencies between 500 MHz and 1 GHz. What is the bandwidth of a signal?**

Bandwidth = highest frequency − lowest frequency
= 1 GHz − 500 MHz
= 1000 MHz − 500 MHz (since 1 GHz = 1000 MHz)
= **500 MHz** (= 500 × 10^6 Hz = 5 × 10^8 Hz).

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** Tanvi's broadband plan is 16 Mbps. She expects a 40 MB video to download in about 2.5 seconds, but it takes about 20 seconds. Explain her mistake with calculation.

::: solve
Step: The plan speed is in megabits per second (small b), while the file size is in megabytes (capital B).
Step: 1 byte = 8 bits, so 40 MB = 40 × 8 = 320 Mb.
Step: Time = 320 Mb ÷ 16 Mbps = 20 seconds; she wrongly divided 40 by 16 to get 2.5 seconds.
Step: Equivalently, 16 Mbps = 16 ÷ 8 = 2 MBps, and 40 MB ÷ 2 MBps = 20 s.
Answer: Tanvi mixed up bits and bytes. Her plan speed, 16 Mbps, is in megabits per second, but the file size, 40 MB, is in megabytes, and one byte is 8 bits. Converting the file to bits gives 40 × 8 = 320 megabits. Dividing by the data rate gives 320 ÷ 16 = 20 seconds, which matches what she observed. Her estimate of 2.5 seconds came from dividing 40 by 16 directly, as if the plan were 16 MBps. Put another way, 16 Mbps is only 2 MBps, so a 40 MB file needs 20 seconds even at full speed.
:::

**Q2.** A company links two buildings 3 km apart with a single optical fibre and finds that data can flow only one way at a time on it. Explain why, and what should be done for full-duplex communication.

::: solve
Step: Optical fibre carries light pulses sent by an LED or laser at one end to a light detector at the other end.
Step: The light-source and detector arrangement means one fibre carries data in one direction only; it is unidirectional.
Step: Using one fibre for both directions means taking turns, which at best gives half-duplex operation.
Step: For full-duplex, lay a pair of fibres, one for each direction, so both buildings can send at the same time.
Answer: Optical fibre carries data as pulses of light, produced by a light source at the sending end and picked up by a detector at the receiving end, so one fibre works in one direction only. With a single fibre, the two buildings can only take turns (or communicate one way), so the link behaves at best as half-duplex. For full-duplex communication, where both buildings send and receive at the same time, the company must use two fibres, one for each direction; fibre cables usually contain many strands, so this is easily arranged. The 3 km distance itself is no problem, because fibre has very low loss.
:::

### Long answer question (5 marks)

**Q3.** Rohan makes a video call to his grandmother in another city using an app on his phone over home Wi-Fi. Identify the components of data communication, the mode of communication, the switching technique and the protocols involved, and explain how his voice reaches her.

::: solve
Step: Components: phones are sender and receiver in turn; voice and video form the message; Wi-Fi radio waves, fibre and mobile links are the media; TCP/IP, VoIP and Wi-Fi rules are the protocols.
Step: Both can talk and see each other at the same time, so the mode is full-duplex.
Step: The voice is digitised, compressed and cut into packets, each with destination address and sequence number.
Step: Packets go through the Wi-Fi access point and router to the ISP and across the Internet by any available route: packet switching.
Step: At her phone the packets are reassembled in order and turned back into sound; IP addresses and routes, while the app's VoIP rules handle real-time delivery.
Answer: All five components of data communication can be identified. Rohan's phone and his grandmother's phone are both sender and receiver, since each sends and receives at once. The message is their voice and video. The media are several: radio waves of the Wi-Fi network between Rohan's phone and the access point, the cable or optical fibre between his router and the ISP, the fibre backbones of the Internet, and at her end Wi-Fi or the 4G/5G mobile network. The protocols include Wi-Fi (IEEE 802.11), TCP/IP and the VoIP rules of the app.
Answer: Since both of them can speak and listen at the same time, the communication is full-duplex. The app converts Rohan's analog voice into digital data, compresses it and cuts it into small packets. Each packet carries a header with her phone's address and a sequence number. This is packet switching: no circuit is reserved, so each packet is routed independently by routers and may take a different path through the Internet, sharing links with millions of other users.
Answer: IP is responsible for addressing each packet and for routing it from network to network. At the grandmother's phone the packets are put back in the right order, decompressed and converted back into sound and pictures. For live calls a slightly late packet is often skipped rather than re-sent, so a slow connection shows up as breaking voice or a frozen picture. This is why VoIP calls are cheap and work over any Internet connection, but depend on its speed and reliability.
:::

## Practice questions

1. (1 mark) Name the unit of bandwidth.
2. (1 mark) Which wireless medium is used in TV remote controls?
3. (1 mark) Expand POP3 and TELNET.
4. (1 mark) Which switching technique is used on the Internet?
5. (2 marks) Convert 2.5 Mbps into bps (use NCERT's convention).
6. (2 marks) Give one example each of simplex, half-duplex and full-duplex communication.
7. (2 marks) Differentiate between HTTP and HTTPS (two points).
8. (2 marks) State the roles of TCP and IP in TCP/IP.
9. (3 marks) A channel carries frequencies from 2.4 GHz to 2.5 GHz. Find its bandwidth in MHz and in Hz.
10. (3 marks) Write three differences between circuit switching and packet switching.
11. (3 marks) What is VoIP? Give two advantages and one disadvantage.
12. (4 marks, case-based) Hillview Academy in a hilly town wants to connect (a) its two buildings 60 m apart, (b) its office to a branch 50 km away across hills where cables cannot be laid, (c) a projector to a laptop on the same desk. It also wants teachers to log in to the school server from home and to e-mail parents. Suggest a suitable medium for (a), (b) and (c), and protocols for sending e-mail and for downloading e-mail.

### Answers

1. Hertz (Hz).
2. Infrared.
3. POP3: Post Office Protocol version 3. TELNET: Teletype Network.
4. Packet switching.
5. 2.5 Mbps = 2.5 × 2^20 bps = 2.5 × 1,048,576 = **2,621,440 bps**.
6. Simplex: keyboard to computer (or radio broadcast). Half-duplex: walkie-talkie. Full-duplex: telephone call.
7. (i) HTTP sends data as plain text, while HTTPS encrypts data using SSL/TLS, so it cannot be read if intercepted. (ii) HTTP normally uses port 80; HTTPS uses port 443 and shows a padlock with `https` in the address, after verifying the site's digital certificate.
8. **IP** gives each device a unique IP address, puts source and destination addresses on each packet and routes the packets (possibly by different paths). **TCP** breaks the message into numbered packets at the sender, makes sure all packets arrive (re-sending lost ones) and reassembles them in the correct order at the receiver.
9. Bandwidth = 2.5 GHz − 2.4 GHz = 0.1 GHz = **100 MHz** = 100 × 10^6 Hz = **100,000,000 Hz** (10^8 Hz).
10. (i) Circuit switching sets up a dedicated path before communication; packet switching does not reserve a path. (ii) In circuit switching all data follow the same path in order; in packet switching packets may take different routes and are reassembled at the destination. (iii) In circuit switching the path is reserved even when idle, wasting capacity; in packet switching links are used only while packets pass and are shared by many users. (Also: the telephone network uses circuit switching, the Internet uses packet switching.)
11. VoIP (Voice over Internet Protocol) is a technology for making voice and video calls over the Internet: the voice is digitised, compressed, broken into packets, sent using IP and reassembled into sound at the other end. Advantages: very low cost, even for international calls; can carry voice, video and data together, with features such as conference calling. Disadvantage: call quality depends on the Internet connection, so low bandwidth causes delay and broken voice (and it fails during power or Internet outages).
12. (a) Twisted pair (Ethernet) cable: cheap, and 60 m is within its 100 m limit (optical fibre if very high speed is wanted). (b) Microwave link with dish antennas on towers in line of sight (or a satellite link), since cables cannot be laid across the hills; radio waves are another option. (c) Bluetooth, or a short cable (USB/HDMI); infrared is possible for very short line-of-sight links. Sending e-mail: **SMTP**. Downloading e-mail: **POP3** (or IMAP). (For teachers logging in to the school server from home, a remote-login protocol such as TELNET, or better SSH, is used.)
