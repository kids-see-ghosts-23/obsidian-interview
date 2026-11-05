# HPE Networking Role (India) — Fresher Interview Preparation

> **How to use this file:** Read it top to bottom once, then drill the ⭐ sections the night before. Every answer is written the way you should *say* it in the interview. Don't memorise word-for-word — understand each answer well enough to explain it to a friend.

> **Last updated:** 30 September 2026. Facts about HPE verified against public sources on that date.

---

## 0. Know the Company (60 seconds — say this when asked "What do you know about HPE?")

- **HPE** = Hewlett Packard Enterprise. Focuses on enterprise: servers, storage, hybrid cloud, and **networking**. Do not confuse with HP Inc. (the PC/printer company) — they split in 2015.
- **Networking is now HPE's growth engine.** HPE acquired **Aruba Networks** in 2015 (wireless/campus networking).
- **In July 2025, HPE closed the ~$14 billion acquisition of Juniper Networks** — a major rival of Cisco. This is the single most important current fact for a networking interview.
- After the deal, HPE Networking combines **Aruba (campus/wireless)** + **Juniper (data centre/routing/Mist AI)**.
- As part of the **DOJ settlement** (June 2025), HPE agreed to divest its **Instant On** (SMB Wi-Fi) business and license some Juniper software to competitors.
- Flagship platforms worth *naming* (not deep-diving) in the interview: **Aruba Central** (cloud management), **Juniper Mist** (AI-driven networking), **ClearPass** (network access control), **CX switches** (AOS-CX operating system), **Junos OS** (Juniper's OS).
- HPE India R&D centres: **Bengaluru, Hyderabad, Chennai, Pune**. Say you're open to the location you actually are.

> ⚠️ Keep this section short in the interview — 3–4 sentences. Interviewers can tell rehearsed company facts; deliver them naturally.

---

## Part A — Absolute Basics (if the interviewer starts from zero)

### Q1. What is a computer network?
A computer network is two or more devices connected so they can share data and resources (files, printers, internet). Devices communicate using agreed rules called **protocols**. Networks are classified by size: **PAN** (personal, ~Bluetooth), **LAN** (home/office), **MAN** (city), **WAN** (country/world — the Internet is the biggest WAN).

### Q2. What is a protocol? Give examples.
A protocol is a standard set of rules two devices follow to communicate — like grammar for a conversation. Both sides must speak the same protocol or nothing makes sense.
Examples: **HTTP/HTTPS** (web), **TCP/UDP** (transport), **IP** (addressing/delivery), **DNS** (names → IPs), **DHCP** (automatic IP assignment), **ARP** (IP → MAC mapping), **OSPF/BGP** (routing).

### Q3. What is bandwidth vs latency vs throughput? ⭐
- **Bandwidth** — the *capacity* of the link: maximum data per second (e.g., 100 Mbps). Think "width of the pipe."
- **Latency** — the *delay*: time for one bit to travel source → destination. Think "length of the pipe." Caused by propagation distance, router processing, queuing.
- **Throughput** — the *actual* achieved transfer rate. Always ≤ bandwidth because of overheads, retransmissions, congestion.
- Bonus: **Jitter** = variation in latency; matters for real-time traffic like voice/video calls.

Analogy: bandwidth = how wide the highway is, latency = how long the highway is, throughput = how much traffic actually gets through today.

### Q4. What are LAN, MAN, WAN, PAN? ⭐
| Type | Scope | Example |
|---|---|---|
| **PAN** | ~10 m, personal | Bluetooth headset, USB tethering |
| **LAN** | Building/campus | Office Ethernet, home Wi-Fi |
| **MAN** | City | Cable TV network, city metro fibre |
| **WAN** | Country/world | The Internet, bank branch network |

LANs are fast and privately owned; WANs connect geographically separated LANs, usually over leased provider links.

### Q5. What are unicast, broadcast, multicast, anycast?
- **Unicast** — one sender → one receiver (normal traffic).
- **Broadcast** — one → *all* devices in the local network (e.g., ARP request). Routers do **not** forward broadcasts.
- **Multicast** — one → many *subscribed* devices only (IPTV, video conferencing). Efficient for group delivery.
- **Anycast** — one address advertised from many locations; routers deliver to the *nearest* one (used by DNS root servers, CDNs).

### Q6. What is a node, host, end device, and medium?
- **Node** — any device on the network (PC, router, switch, printer).
- **Host** — a node with an IP address that sends/receives user traffic (end devices).
- **Medium** — the physical path: copper cable (Ethernet), fibre optic (light), or radio (Wi-Fi).

---

## Part B — The OSI & TCP/IP Models ⭐⭐ (Asked in almost every interview)

### Q7. Explain the OSI model and each layer.
OSI (**Open Systems Interconnection**) is a 7-layer conceptual model that standardises network communication so different vendors' equipment can interoperate. Each layer serves the one above it and uses the one below.

| # | Layer | What it does | PDU | Protocols/Devices |
|---|---|---|---|---|
| 7 | **Application** | Interface for user apps; network services | Data | HTTP, DNS, SMTP, FTP, SSH |
| 6 | **Presentation** | Format translation, encryption, compression | Data | TLS/SSL, JPEG, ASCII |
| 5 | **Session** | Starts/manages/ends sessions; checkpoints | Data | NetBIOS, RPC |
| 4 | **Transport** | Process-to-process delivery, reliability, ports | Segment (TCP) / Datagram (UDP) | TCP, UDP |
| 3 | **Network** | Logical addressing + routing between networks | Packet | IP, ICMP, OSPF; **Router** |
| 2 | **Data Link** | Node-to-node delivery on same link, MAC addressing, error detection | Frame | Ethernet, ARP(ish); **Switch** |
| 1 | **Physical** | Raw bits as electrical/light/radio signals | Bits | Cables, hub, repeater |

**Mnemonic (top→down):** "**A**ll **P**eople **S**eem **T**o **N**eed **D**ata **P**rocessing"
**Mnemonic (bottom→up):** "**P**lease **D**o **N**ot **T**hrow **S**ausage **P**izza **A**way"

**Follow-up trap — "Why is ARP at Layer 2?"** Strictly, ARP sits between L2 and L3: it resolves a Layer 3 IP address into a Layer 2 MAC address. Most textbooks put it in L2 because frames carry it. Say exactly that — it shows nuance.

**Follow-up — "Why did OSI fail / why TCP/IP?"** OSI was a great *teaching* model but arrived late and was complex; TCP/IP was simpler and shipped first, so the Internet runs on TCP/IP's 4-layer model. OSI survives as the shared vocabulary.

### Q8. TCP/IP model and how it maps to OSI? ⭐
TCP/IP has 4 layers:
```
Application  ← OSI 5+6+7  (HTTP, DNS, SSH)
Transport    ← OSI 4      (TCP, UDP)
Internet     ← OSI 3      (IP, ICMP, ARP)
Network Access/Link ← OSI 1+2 (Ethernet, Wi-Fi)
```
It's the *practical* model the Internet actually uses; OSI is the *reference* model for discussion.

### Q9. What is encapsulation? ⭐
As data moves **down** the stack, each layer adds its own header (and at L2, a trailer) — like putting a letter in envelopes, each labelled for the next stage:

```
Data → +TCP header = Segment → +IP header = Packet → +Eth header+trailer = Frame → Bits
```
On the receiving side, **decapsulation** strips each header in reverse order. Each layer's header is read only by the peer layer on the other device.

**PDU names (memorise):** L4 = **Segment**, L3 = **Packet**, L2 = **Frame**, L1 = **Bits**. ("Some People Fear Birthdays.")

### Q10. What are Layer 2 vs Layer 3 devices?
- **Hub** (L1): dumb repeater — sends everything to every port; one collision domain; obsolete.
- **Switch** (L2): learns **MAC addresses** and forwards frames only to the right port; each port = its own collision domain; one broadcast domain unless VLANs are used.
- **Router** (L3): forwards **packets** between different IP networks using routing tables; separates both collision *and* broadcast domains.

**One-liner:** *Switch = MAC table, Router = routing table.*

---

## Part C — Data Link Layer (Switching) ⭐⭐ (Core for HPE/Aruba roles)

### Q11. What is a MAC address? ⭐
A **Media Access Control** address is a 48-bit (6-byte) hardware address burned into the NIC, written as 6 hex octets: `00:1A:2B:3C:4D:5E`.
- First 3 bytes = **OUI** (manufacturer ID), last 3 = device serial.
- It's **local** in scope — only meaningful on the local LAN; it does not travel across routers. When a packet crosses a router, the L2 frame is rebuilt with new MACs, but the IP addresses stay the same.

### Q12. What is a NIC?
Network Interface Card — the hardware (or virtual card) that connects a device to a network; it has the MAC address and does the L1/L2 work of sending/receiving frames.

### Q13. Explain ARP. ⭐⭐ (Very frequently asked)
**Address Resolution Protocol** answers: "I know this IPv4 address — what's its MAC?"

```
Host A wants to send to 192.168.1.10 on the same LAN:
1. A checks its ARP cache — miss.
2. A broadcasts an ARP Request: "Who has 192.168.1.10? Tell 192.168.1.5."
3. Every host on the LAN gets it; only .10 replies (unicast):
   "192.168.1.10 is at aa:bb:cc:dd:ee:ff."
4. A caches the mapping (~minutes), then sends the frame.
```
- **Why broadcast?** At that moment nobody knows who owns the IP, so ask everyone.
- **Gratuitous ARP**: a host announces its own IP→MAC mapping unasked (e.g., after failover) so others update caches.
- IPv6 doesn't use ARP — it uses ** NDP (Neighbor Discovery)** over ICMPv6.
- Interview flex: because ARP requests are broadcast, one request lets *every* host cache your mapping.

### Q14. How does a switch learn and forward frames? ⭐⭐
A switch builds a **MAC address table** (CAM table):
1. A frame arrives; the switch records the **source MAC + incoming port** in the table (learning).
2. It looks up the **destination MAC**:
   - **Known unicast** → forward out that one port only.
   - **Unknown unicast** → flood out all other ports (the reply will teach the switch where it is).
   - **Broadcast/multicast** → flood to all ports in the VLAN.
3. Table entries age out (typically 300 s) so the switch adapts when devices move.

### Q15. What are collision domain vs broadcast domain? ⭐
- **Collision domain** — segment where two devices transmitting simultaneously would collide. Each switch port = 1 collision domain (so switches *eliminate* collisions between ports). A hub = 1 big collision domain.
- **Broadcast domain** — extent to which a broadcast frame travels. All switch ports by default = 1 broadcast domain; **each router interface = boundary of a broadcast domain**; VLANs also break up broadcast domains.
- Memory aid: *Switches break up collisions, routers (and VLANs) break up broadcasts.*

### Q16. What is a VLAN and why use one? ⭐⭐ (HPE/Aruba favourite)
**Virtual LAN** — one physical switch logically sliced into multiple isolated broadcast domains (e.g., VLAN 10 = HR, VLAN 20 = Engineering). Traffic in one VLAN cannot reach another without a router/L3 switch.

Why:
1. **Security** — guests can't even see HR traffic.
2. **Smaller broadcast domains** — less noise.
3. **Flexibility** — group people by *function*, not by *floor*; moving a desk doesn't change their network.

- **Tagging:** IEEE **802.1Q** inserts a 4-byte tag into the Ethernet frame carrying the VLAN ID (12 bits → 4094 usable VLANs). VLAN 1 is the factory default.
- **Access port** — belongs to one VLAN, connects to end devices. **Trunk port** — carries many VLANs between switches, tagged.
- **Inter-VLAN routing:** done by a router ("router-on-a-stick" with subinterfaces) or more commonly an **L3 switch** with **SVIs** (Switch Virtual Interfaces).
- Say the HPE/Aruba word: ports/VLANs on Aruba CX are configured in the CLI under `vlan` contexts; worth knowing it exists, not the syntax.

### Q17. What is STP and why do we need it? ⭐
**Spanning Tree Protocol (IEEE 802.1D)** prevents **Layer 2 loops**. Redundant switch links are great for failover, but Ethernet frames have no TTL — a loop means broadcast frames circulate forever (**broadcast storm**) and melt the network.

- STP elects a **root bridge** (lowest **bridge priority + MAC** = lowest bridge ID), then blocks redundant ports until they're needed.
- **BPDU** (Bridge Protocol Data Unit) = the hello frames switches exchange every 2 s to maintain the tree.
- Port states: **Blocking → Listening → Learning → Forwarding** (disabled as a 5th state).
- **Rapid STP (802.1w)** converges in seconds instead of 30–50 s.
- If asked about vendors: modern Aruba CX switches default to RSTP-compatible operation; mention **MSTP** (802.1s) maps multiple VLANs to one STP instance for efficiency.

### Q18. What is link aggregation (LACP)? ⭐
Combining several physical links into one logical link for **more bandwidth** and **redundancy** (one cable fails, the others keep working; no loops because STP sees it as one link). **LACP** (Link Aggregation Control Protocol, 802.3ad/802.1AX) negotiates the bundle automatically. HPE/Aruba calls it a "trunk" (confusingly), Cisco "EtherChannel."

### Q19. What is a collision in Ethernet, and CSMA/CD?
Older shared Ethernet (hubs/coax): devices listened before transmitting (**CSMA/CD** — Carrier Sense Multiple Access with Collision Detection). If two transmitted at once → collision → both back off a random time and retry. Modern **switched, full-duplex** Ethernet has no collisions, so CSMA/CD is legacy — but it's a classic fresher question. Wi-Fi uses **CSMA/CA** (Collision *Avoidance*) because a wireless radio can't detect collisions while transmitting.

### Q20. What is MTU?
Maximum Transmission Unit — the largest payload a frame can carry; standard Ethernet = **1500 bytes**. Bigger IP packets must be fragmented (or dropped if the DF flag is set, triggering ICMP "Fragmentation Needed"). **Jumbo frames** (e.g., 9000 bytes) are used in data centres/storage for efficiency.

---

## Part D — Network Layer (IP, Subnetting, Routing) ⭐⭐

### Q21. IPv4 address basics ⭐⭐
32-bit address in dotted decimal: `192.168.1.10`. Two parts: **network** portion + **host** portion, split by the **subnet mask** (e.g., `/24` = `255.255.255.0` = first 24 bits network).

**Special addresses (know cold):**
- `127.0.0.1` — loopback ("localhost"; whole 127/8 is reserved).
- `0.0.0.0` — "any/unspecified" (default route, DHCP discover).
- `255.255.255.255` — limited broadcast.
- First address of a block = **network address**; last = **broadcast address**; neither is assignable.

### Q22. IP classes vs CIDR ⭐
Legacy classes (interview trivia now):
| Class | First octet | Default mask | Use |
|---|---|---|---|
| A | 1–126 | /8 | Huge networks |
| B | 128–191 | /16 | Medium |
| C | 192–223 | /24 | Small |
| D | 224–239 | — | Multicast |
| E | 240–255 | — | Experimental |

(127.x is loopback, hence missing from A.)
**CIDR (Classless Inter-Domain Routing)** replaced classes: the `/n` says exactly how many bits are network. `192.168.1.0/24` and `10.1.0.0/16` both make sense without class rules. Enabled flexible prefix sizes and route aggregation, which slowed IPv4 exhaustion.

### Q23. Private vs public IPs + NAT ⭐⭐
**Private ranges (RFC 1918)** — free, reusable, *not routable on the Internet*:
- `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`
- Plus **APIPA/link-local** `169.254.0.0/16` — self-assigned when DHCP fails (great practical point: "169.254 in `ipconfig` means DHCP is broken").

**Public** = unique globally, ISP-assigned. **NAT** (Network Address Translation) on your router converts between the two. **PAT** (Port Address Translation — what home routers do) maps many private IPs to one public IP using different source ports, keeping a translation table. Benefits: conserves IPv4, hides internal topology; cost: breaks true end-to-end reachability (why we need port forwarding).

### Q24. Subnetting — the skill they love to test ⭐⭐⭐
**Why subnet?** Split a big network into smaller ones: less broadcast traffic, better security isolation, less wasted addressing.

**The only math you need:**
- Each borrowed bit doubles subnets; each host bit gives 2^h addresses, minus 2 (network + broadcast).
- Powers of 2 to memorise: 2⁷=128, 2⁸=256, 2⁹=512, 2¹⁰=1024, 2¹⁶=65,536.
- Mask cheat row: `/24=255.255.255.0`, `/25=128`, `/26=192`, `/27=224`, `/28=240`, `/29=248`, `/30=252`.

**Worked example 1** (say this aloud in the interview):
> "Take `192.168.1.0/24`. I need 4 subnets → borrow 2 bits → `/26`. Each /26 has 2⁶=64 addresses, **62 usable hosts**, and blocks start at 0, 64, 128, 192:
> `192.168.1.0/26` → hosts .1–.62, broadcast .63
> `192.168.1.64/26` → hosts .65–.126, broadcast .127
> `192.168.1.128/26` → hosts .129–.190, broadcast .191
> `192.168.1.192/26` → hosts .193–.254, broadcast .255"

**Worked example 2:**
> "`10.0.0.0/8` needs subnets of ~500 hosts each. 500 ≤ 2⁹=512 → but 512 addresses need 9 host bits; we need network bits too, so use `/23` (2⁹=512 addresses, 510 usable): `10.0.0.0/23`, `10.0.2.0/23`, `10.0.4.0/23`…" (block size = 256−mask octet = 2 in the third octet).

**Magic-number shortcut:** for `x.y.z.w/n`, block size in the interesting octet = 256 − subnet-mask value there. Subnets start at multiples of that.

**/30 vs /31:** /30 = 2 usable hosts (classic point-to-point link); /31 allows 2 addresses used as point-to-point (RFC 3021).

**Practice: "Which subnet does 192.168.1.130/26 belong to?"** → 130 falls in the 128–191 block → `192.168.1.128/26`, broadcast 191, hosts 129–190.

### Q25. IPv4 vs IPv6 ⭐⭐
| | IPv4 | IPv6 |
|---|---|---|
| Size | 32-bit (≈4.3B addresses) | **128-bit** (≈3.4×10³⁸) |
| Notation | Dotted decimal | 8 hex groups, colons |
| Config | Manual/DHCP | Auto (**SLAAC**), DHCPv6 |
| Broadcast | Yes | **No** (multicast + anycast instead) |
| IPsec | Optional | Designed-in support |
| Header | Variable, 20–60 B | Fixed 40 B (faster processing) |
| NAT | Heavily used | Not needed (end-to-end model) |

Notation shortcuts: drop leading zeros; `::` replaces one run of all-zero groups (only once): `2001:0db8::7334`. IPv6 migration mechanisms: **dual stack** (run both), **tunnelling** (IPv6-in-IPv4), **NAT64/DNS64** (translate).

### Q26. What is DHCP and the DORA process? ⭐⭐
**Dynamic Host Configuration Protocol** hands devices their network config automatically: IP, mask, gateway, DNS. Ports: **UDP 67 (server) / 68 (client)**.

**DORA:**
1. **D**iscover — client broadcasts "any DHCP server out there?" (source 0.0.0.0 → 255.255.255.255)
2. **O**ffer — server offers an IP.
3. **R**equest — client formally asks for (usually) the first offer.
4. **A**cknowledge — server confirms + lease time.

Leases renew at 50% of lease time. If DHCP fails → APIPA `169.254.x.x`. One-liner: *DHCP gives you "who you are" (IP); DNS tells you "where others are" (names).*

### Q27. ICMP, ping, traceroute ⭐⭐
**ICMP** (Internet Control Message Protocol) = IP's error/reporting helper. No ports; rides inside IP.
- **ping** = ICMP Echo Request/Reply → "is the host reachable and how slow?"
- **traceroute/tracert** = exploits **TTL**: sends packets with TTL=1,2,3…; each router that decrements TTL to 0 drops the packet and returns **ICMP Time Exceeded**, revealing its address. You learn every hop and where delay/loss starts.
- Other messages: Destination Unreachable, Redirect.

### Q28. Routing basics: static vs dynamic ⭐⭐
- **Static routes** — hand-entered by admin. Predictable, zero protocol overhead, but don't adapt. Perfect for small setups or a single exit point. **Default route (`0.0.0.0/0`)** = "send everything else to the gateway" — the most important static route.
- **Dynamic routing protocols** — routers advertise and learn routes automatically, adapting to failures.

| Protocol | Type | Scope | Notes |
|---|---|---|---|
| **RIP** | Distance-vector | Small nets | Hop-count metric, max 15 hops, slow — legacy |
| **OSPF** | **Link-state** | Enterprise intra-AS | Fast convergence, Dijkstra SPF, areas; *open standard* — the enterprise favourite |
| **EIGRP** | Advanced DV | Cisco shops | Cisco-proprietary roots |
| **BGP** | **Path-vector** | **Internet backbone / inter-AS** | The routing protocol of the Internet; policy-driven |

**Distance-vector vs link-state (the conceptual question):** DV = "tell your *neighbours* about the whole map" (routing by rumour, e.g., RIP); LS = "tell *everyone* about your *neighbours*" (each router builds the full topology map, then runs SPF).

- **Administrative Distance** — trust ranking when two protocols offer the same route (Cisco defaults: Connected 0, Static 1, eBGP 20, OSPF 110, RIP 120).
- **Convergence** = time for all routers to agree on the topology after a change — the key metric of a routing protocol.
- **AS (Autonomous System)** — a network under one administrative control (like HPE's or an ISP's); OSPF runs *inside* an AS, BGP *between* ASes.

### Q29. What happens to L2 vs L3 headers across a routed path? ⭐
IP addresses of source/destination **never change** hop to hop (until NAT); **MAC addresses change on every hop** (frame rewritten link by link). Each router: decapsulates L2 → routes on IP → re-encapsulates new L2. If they ask "how does the packet know where to go at each hop": routing table picks the next hop, ARP resolves that hop's MAC, TTL decremented, frame rebuilt.

---

## Part E — Transport Layer (TCP/UDP) ⭐⭐⭐ (Guaranteed question area)

### Q30. TCP vs UDP — the single most-asked networking question ⭐⭐⭐
| | **TCP** | **UDP** |
|---|---|---|
| Connection | Connection-oriented (handshake) | Connectionless |
| Reliability | Guaranteed, with ACKs + retransmit | Best-effort, no guarantee |
| Ordering | In-sequence delivery | Application's problem |
| Speed/overhead | Slower, 20–60 B header | Fast, 8 B header |
| Flow/congestion control | Yes | No |
| Use cases | Web, email, file transfer | DNS lookup, VoIP, video, gaming, DHCP |

**How to answer (fresher-safe):** *"Use TCP when losing data is unacceptable (a web page, a file); use UDP when being late is worse than being lost (live voice), or when the app can handle retransmission itself (DNS retries, QUIC builds reliability over UDP)."*

Know one example deep: **DNS uses UDP 53** because a single query/answer is tiny — a handshake would triple the cost; if there's no reply it just retries. (DNS falls back to TCP for zone transfers and large responses.)

### Q31. Explain the TCP 3-way handshake ⭐⭐⭐
```
Client                     Server
  |———— SYN, seq=x ————————→|   "I want to talk; my numbering starts at x"
  |←—— SYN+ACK, seq=y, ack=x+1 —|  "OK; I start at y, I got your x"
  |———— ACK, ack=y+1 ——————→|   "Got your y. Let's talk."
```
Both sides synchronise **sequence numbers (SYN = synchronise)** and agree both directions work. **Why 3 and not 2?** After two messages, the *client* knows the connection is up in both directions, but the *server* doesn't know the client received its SYN — the third ACK closes that loop. (And protects against duplicate/delayed SYNs opening ghost connections.)

Teardown = **4-way**: FIN → ACK → FIN → ACK (each side closes independently). The active closer waits in **TIME_WAIT** (2×MSL) so a lost final ACK can be resent and old duplicate segments die off.

### Q32. How does TCP provide reliability? ⭐⭐
- **Sequence numbers** order every byte and detect loss.
- **Cumulative ACKs** — "I've received everything up to N"; duplicates of the same ACK signal a gap.
- **Retransmission** on timeout or 3 duplicate ACKs (**fast retransmit**).
- **Checksum** detects corrupted segments.

### Q33. Flow control vs congestion control ⭐⭐ (Differentiate clearly!)
- **Flow control** protects the **receiver**: sliding window — receiver advertises `rwnd` (available buffer); sender stays within it. End-to-end.
- **Congestion control** protects the **network**: sender keeps its own congestion window `cwnd`; algorithms:
  - **Slow start** — cwnd doubles per RTT (exponential) until threshold.
  - **Congestion avoidance** — linear +1 per RTT (**AIMD** = additive increase, multiplicative decrease).
  - **Fast retransmit/fast recovery** — on 3 dup-ACKs, retransmit and halve instead of collapsing.
- Interview line: *"Flow control is about 'don't drown the receiver'; congestion control is about 'don't jam the network' — TCP maintains both windows and sends to the minimum."*

### Q34. What is a port? Well-known ports ⭐⭐
A port (16-bit number) identifies the *application/process* on a host — IP delivers to the machine, port delivers to the program. Range 0–65535; **well-known 0–1023**.

**Memorise (asked constantly):**
| Port | Service | Transport |
|---|---|---|
| 20/21 | FTP data/control | TCP |
| 22 | SSH | TCP |
| 23 | Telnet (insecure!) | TCP |
| 25 | SMTP | TCP |
| 53 | DNS | UDP (+TCP) |
| 67/68 | DHCP server/client | UDP |
| 80 | HTTP | TCP |
| 110 | POP3 | TCP |
| 143 | IMAP | TCP |
| 443 | HTTPS | TCP |
| 3389 | RDP | TCP |

**Socket** = IP:port pair; a connection = the 4-tuple (src IP, src port, dst IP, dst port).

### Q35. What is a socket? TCP vs UDP socket behaviour?
Endpoint of communication identified by IP+port. A TCP socket is **connected** (stateful: LISTEN, SYN_SENT, ESTABLISHED…); a UDP socket is connectionless — the same socket can send to many destinations. Server listening socket: `bind()` → `listen()` → `accept()`.

### Q36. What is a half-open connection / SYN flood? ⭐
**SYN flood** DoS: attacker sends thousands of SYNs and never completes the handshake; the server's half-open connection queue fills → legitimate users blocked. Defences: **SYN cookies** (encode state in the sequence number instead of storing it), shorter timeouts, rate limiting, upstream filtering.

---

## Part F — Application Layer + Everyday Protocols ⭐⭐

### Q37. HTTP basics and methods ⭐
HTTP = stateless request/response protocol of the web (TCP 80).
- **GET** (read), **POST** (create/submit), **PUT** (replace), **PATCH** (partial update), **DELETE**, **HEAD** (headers only), **OPTIONS**.
- **Idempotent** = same result if repeated: GET/PUT/DELETE are; POST isn't (double-submit creates twice).
- **Status codes:** 2xx success (200 OK, 201 Created, 204 No Content), 3xx redirect (301 permanent, 302 temporary, 304 cached), 4xx client error (**401 unauthenticated vs 403 unauthorised** — know this distinction!), 5xx server error (500, 502 Bad Gateway, 503, 504).

### Q38. HTTP vs HTTPS ⭐⭐
HTTPS = HTTP inside a **TLS** tunnel (port 443). TLS handshake: server presents its **certificate** (signed by a trusted **CA**), client verifies it, both derive a **symmetric** session key via asymmetric crypto, then all traffic is encrypted + integrity-protected. HTTPS protects against eavesdropping and tampering (public Wi-Fi!), and proves server identity.

### Q39. What happens when you type google.com and press Enter? ⭐⭐⭐ (The classic — prepare to say this in 60–90 seconds)
1. **DNS** — browser cache → OS cache → recursive resolver (ISP/8.8.8.8) → root → .com TLD → authoritative server → IP returned, cached at each level.
2. **TCP** — 3-way handshake with the server (SYN → SYN-ACK → ACK) on port 443.
3. **TLS** — certificate check + key exchange → encrypted session (for HTTPS).
4. **HTTP request** — `GET / HTTP/1.1` (or HTTP/2) with Host header.
5. **Server side** — load balancer → web server → app logic → database → response built.
6. **HTTP response** — 200 OK + HTML; browser parses HTML → fetches CSS/JS/images (repeating the cycle) → renders the page.
7. Connection stays alive (keep-alive) for more requests.

Bonus depth for networking roles: before DNS, the host needed an IP itself (DHCP) and a gateway MAC (ARP); the packet crosses your NAT router, several routers (each hop rewrites MACs, TTL decrements) to the server. Traceroute shows those hops.

### Q40. DNS deep-ish dive ⭐⭐
Hierarchical, distributed naming database.
- **Recursive resolver** (ISP/Google 8.8.8.8/Cloudflare 1.1.1.1) does the legwork: **root** (.) → **TLD** (.com) → **authoritative** (google.com's own server). Queries down the chain, answers cached upward.
- **Iterative vs recursive:** resolver asks iteratively ("just point me closer"); your PC makes one recursive request ("get me the answer").
- **Record types:** **A** (name→IPv4), **AAAA** (→IPv6), **CNAME** (alias→name), **MX** (mail), **NS** (which servers are authoritative), **TXT** (proof/SPF/DKIM), **PTR** (reverse: IP→name).
- **TTL** — how long a record may be cached.
- **DNS uses UDP 53** (small Q&A; TCP for zone transfers/large replies).

### Q41. Email protocols: SMTP vs IMAP vs POP3 ⭐
- **SMTP** (25/587) — *sending/pushing* mail between client→server and server→server.
- **IMAP** (143/993 TLS) — mail stays on server; multi-device sync (the modern default).
- **POP3** (110/995) — downloads and (usually) deletes; single device; legacy.
Memory aid: *SMTP sends, IMAP syncs, POP3 downloads.*

### Q42. What is a proxy / reverse proxy / load balancer? ⭐
- **Forward proxy** — sits in front of *clients* (filtering, anonymity, caching).
- **Reverse proxy** — sits in front of *servers* (TLS termination, caching, protection; clients don't see backend). Examples: Nginx, HAProxy.
- **Load balancer** — distributes traffic across server pool (L4 = by IP/port, L7 = by URL/cookies); health checks pull dead servers out. Algorithms: round-robin, least-connections, IP-hash.

### Q43. What is QoS? ⭐
**Quality of Service** = prioritising traffic so voice/video aren't ruined by a big download. Tools: classification & marking (**DSCP** bits in IP header), queuing priorities, shaping/rate-limiting. Say: "latency, jitter, and loss are what QoS manages — that's why VoIP is prioritised over file downloads."

### Q44. VPN ⭐
**Virtual Private Network** — an encrypted tunnel over a public network making remote users/sites act as if on the private LAN. Site-to-site (office↔office, often IPsec) vs remote-access (laptop→office, often TLS-based). Gives confidentiality (encryption), integrity, and authentication.

---

## Part G — Wireless (Aruba territory — expect at least one!) ⭐⭐

### Q45. 802.11 standards ⭐
| Standard | Frequency | Approx. max rate |
|---|---|---|
| 802.11b | 2.4 GHz | 11 Mbps |
| 802.11a/g | 2.4 (g) / 5 (a) GHz | 54 Mbps |
| 802.11n (Wi-Fi 4) | 2.4/5 | ~600 Mbps |
| 802.11ac (Wi-Fi 5) | 5 GHz | ~Gbps+ |
| 802.11ax (**Wi-Fi 6/6E**) | 2.4/5 (+6 GHz for 6E) | Multi-Gbps, targets *crowded* areas |

Wi-Fi 6's headline features: **OFDMA** (channels split among many devices at once), MU-MIMO, BSS colouring, Target Wake Time (battery savings). Wi-Fi 6E adds the clean 6 GHz band.

### Q46. 2.4 GHz vs 5 GHz ⭐
- **2.4:** longer range, better through walls, fewer non-overlapping channels (only **1, 6, 11**), crowded/interfered (microwaves, Bluetooth).
- **5 GHz:** faster, many more channels, shorter range.
- **6 GHz (6E):** wide open spectrum, no legacy devices.

### Q47. Infrastructure vs ad-hoc mode; BSS/ESSID
- **Ad-hoc:** devices talk directly, no AP.
- **Infrastructure mode** (normal): all traffic flows through an **AP** (Access Point). A single AP + its clients = a **BSS** (its ID = **BSSID** = the AP's MAC). Multiple APs with the same **SSID** form an **ESS** so you roam seamlessly.
- **SSID** = the network *name*; **BSSID** = the AP's MAC.

### Q48. WEP vs WPA/WPA2/WPA3 ⭐
| | Status |
|---|---|
| **WEP** | Broken (weak RC4-based); never use |
| **WPA** | Emergency fix over WEP; also deprecated |
| **WPA2** | AES-CCMP; the 15-year standard; personal (PSK) & enterprise (802.1X) modes |
| **WPA3** | Current: **SAE** handshake (resists offline dictionary attacks on PSK), forward secrecy, 192-bit enterprise suite |

**Personal vs Enterprise:** Personal = one shared password (PSK). Enterprise = per-user login via a **RADIUS** server using **802.1X** — the corporate standard (Aruba ClearPass is exactly this kind of server — mention it!).

### Q49. What is roaming / why do clients disconnect while walking?
Client re-associates from one AP to another in the same ESS. Fast/secure roaming standards: 802.11k (neighbour reports), 802.11r (fast transition), 802.11v (BSS steering). controllers/cloud (Aruba Central/Mist) coordinate APs so roaming is seamless.

### Q50. What is a wireless controller / cloud-managed Wi-Fi?
Older model: thin APs tunnel all traffic to a hardware **controller** that does config/roaming/security. Modern Aruba/Mist model: **controllerless** — APs are smart, managed via cloud (**Aruba Central**, **Juniper Mist**), data stays local or breaks out at the AP. This shift is why HPE bought these companies — AI-driven operations (**AIOps**) instead of manual config.

---

## Part H — Network Security & Operations ⭐⭐

### Q51. Firewall — what and where in the stack? ⭐
A device/software that permits or denies traffic by rules (stateful = tracks connections; stateless = per-packet rules). Traditional firewalls work at L3/L4 (IP, port); **next-gen firewalls** add L7 app awareness, IPS, user identity. Placed at network boundaries (perimeter) and between segments.

### Q52. Stateful vs stateless firewall ⭐
Stateless filters each packet independently (ACL style). Stateful keeps a **state table** of active connections — it knows the difference between a reply you asked for and a random packet, so return traffic is allowed automatically.

### Q53. IDS vs IPS ⭐
- **IDS** (Intrusion *Detection* System) — watches copies of traffic, raises alerts. Out-of-band.
- **IPS** (Intrusion *Prevention*) — inline, actively **blocks** malicious traffic in real time.

### Q54. What is 802.1X / NAC? ⭐ (HPE ClearPass relevance!)
**802.1X** = port-based network access control: three roles — **supplicant** (your device), **authenticator** (the switch/AP), **authentication server** (RADIUS, e.g., ClearPass). Until you authenticate, the port only allows authentication traffic. **NAC** (Network Access Control) builds on this: check device health/ posture (patched? antivirus?) before granting (possibly restricted) access. This is bread-and-butter enterprise networking — say you've read about ClearPass if asked.

### Q55. Symmetric vs asymmetric encryption ⭐
- **Symmetric** (AES): one shared key; fast; the key-distribution problem.
- **Asymmetric** (RSA/ECC): public+private key pair; slow; solves distribution & enables signatures.
Real protocols use both: asymmetric to *agree* on a key, symmetric to *encrypt the data* (TLS, IPsec, SSH).

### Q56. Common attacks — one-liners ⭐
| Attack | What it is | Defence |
|---|---|---|
| **MITM** | Attacker secretly relays/alters traffic | TLS, cert validation |
| **ARP spoofing** | Fake ARP replies to intercept LAN traffic | Dynamic ARP inspection, static ARP |
| **DHCP starvation/rogue DHCP** | Exhaust leases / hand out bad gateways | DHCP snooping |
| **DDoS** | Flood from many sources | Rate limiting, CDN/scrubbing |
| **DNS spoofing/poisoning** | Fake DNS answers | DNSSEC, DoH/DoT |
| **Phishing/social engineering** | Trick humans | Awareness, MFA |

**Switch safeguards worth name-dropping:** port security, DHCP snooping, dynamic ARP inspection, BPDU guard — all standard enterprise switch features (Aruba CX included).

### Q57. Troubleshooting methodology + tools ⭐⭐ (They *will* ask "how do you troubleshoot?")
**Method (say this):** *"Define the problem → check the physical/link layer first → work up the OSI layers → change one thing at a time → verify and document."*

**Layer-wise toolbox:**
- `ping` — reachable? (L3)
- `traceroute` — where does the path stop degrading? (L3)
- `ipconfig / ifconfig / ip addr` — do I have a valid IP? 169.254 → DHCP problem (L3)
- `arp -a` — is the gateway MAC learned? (L2)
- `nslookup / dig` — is DNS the culprit? (L7)
- `show` commands on switches (`show interface`, `show vlan`, `show mac-address-table`, `show ip route`) — L2/L3 state
- Cable/link lights, swap cable/port — L1 (never skip L1!)

Classic scenario answer: *"Can't reach the internet" → check IP address (DHCP?) → ping gateway → ping 8.8.8.8 (routing?) → ping google.com (DNS?).* Each step isolates the failing layer.

### Q58. What is a default gateway?
The router IP your host sends to when the destination is outside its subnet. No gateway = local traffic only.

### Q59. What is a loopback interface and why do routers use it?
A virtual interface that never goes down as long as the device is up (127.0.0.1 is the host version; routers use a routable loopback). Routing protocols and management use it as a stable router ID/address independent of any one physical port.

### Q60. What is PoE? ⭐ (Very HPE/Aruba-relevant!)
**Power over Ethernet** (802.3af/at/bt) delivers DC power over the same cable as data — that's how APs, IP cameras, and IP phones are installed without power sockets. Standards: af (15 W), at (30 W), bt (up to ~90 W). A favourite question in networking-hardware companies!

---

## Part I — HPE/Aruba/Juniper-Specific Quick Facts

- **Aruba Central** — cloud platform to manage the whole network (APs, switches, gateways) with AI insights.
- **Juniper Mist** — AI-for-networking platform (marquee tech of the acquisition); Mist AI does anomaly detection, ticket reduction, guided troubleshooting.
- **AOS-CX** — modern Aruba switch OS (CX series switches); **Junos** — Juniper's OS.
- **ClearPass** — Aruba's NAC/RADIUS/802.1X policy server.
- **SD-WAN** — software-defined WAN: centrally controlled, application-aware routing over cheap internet links instead of only expensive MPLS. HPE sells Aruba SD-WAN; expect a definition-level question.
- **AIOps** — applying ML to network operations: detect, predict, and fix issues; the industry's current direction and HPE's pitch.
- If asked "why HPE networking?": mention the **Juniper acquisition making HPE the #2 networking vendor by revenue** (behind Cisco) and the AI-driven networking direction. Genuine enthusiasm beats recitation.

---

# Abbreviations & One-Line Definitions

> ⭐ This is the table you asked for. On the last day, read it 3 times — it's also a great self-quiz (cover the right column).

| Abbreviation | Full Form | One-line Definition |
|---|---|---|
| **AIOps** | Artificial Intelligence for IT Operations | Using ML/analytics to detect and fix network issues automatically. |
| **AIMD** | Additive Increase Multiplicative Decrease | TCP congestion-control strategy: grow window slowly, cut it sharply on loss. |
| **APIPA** | Automatic Private IP Addressing | Self-assigned 169.254.x.x address when DHCP fails. |
| **AP** | Access Point | Device that lets Wi-Fi clients join a wired network. |
| **ARP** | Address Resolution Protocol | Finds the MAC address that matches a known IPv4 address on the LAN. |
| **AS** | Autonomous System | A network (or group) under one administrative control; BGP routes between ASes. |
| **BGP** | Border Gateway Protocol | Path-vector routing protocol that runs the Internet between ASes. |
| **BPDU** | Bridge Protocol Data Unit | Hello frames switches exchange to run Spanning Tree. |
| **BSS/ESS** | Basic/Extended Service Set | One AP + its clients / multiple APs sharing one SSID. |
| **CA** | Certificate Authority | Trusted entity that signs digital certificates (proves identity). |
| **CDN** | Content Delivery Network | Servers placed worldwide to serve cached content from the nearest location. |
| **CIDR** | Classless Inter-Domain Routing | /n notation that replaced fixed IP classes for flexible prefix sizes. |
| **CSMA/CD** | Carrier Sense Multiple Access with Collision Detection | Legacy shared-Ethernet method: listen, transmit, detect collisions, back off. |
| **CSMA/CA** | CSMA with Collision Avoidance | Wi-Fi's variant: avoid collisions since radios can't detect them mid-transmit. |
| **DDoS** | Distributed Denial of Service | Flooding a target from many sources at once to knock it offline. |
| **DHCP** | Dynamic Host Configuration Protocol | Automatically assigns IP, mask, gateway, DNS to devices (UDP 67/68). |
| **DMZ** | Demilitarized Zone | Isolated network segment exposing public-facing servers safely. |
| **DNS** | Domain Name System | Translates names (google.com) into IP addresses (UDP/TCP 53). |
| **DoS** | Denial of Service | Attack that makes a service unavailable by overwhelming it. |
| **DSCP** | Differentiated Services Code Point | Bits in the IP header marking traffic priority for QoS. |
| **DTP** | Dynamic Trunking Protocol | Cisco-proprietary auto-negotiation of trunk ports (disable in prod). |
| **EIGRP** | Enhanced Interior Gateway Routing Protocol | Cisco's advanced distance-vector routing protocol. |
| **ESSID** | Extended Service Set Identifier | Network name shared across multiple APs (usually just "SSID"). |
| **FCS** | Frame Check Sequence | Trailer checksum field in Ethernet frames for error detection. |
| **FTP** | File Transfer Protocol | Legacy unencrypted file transfer (TCP 20/21). |
| **HTTP/HTTPS** | HyperText Transfer Protocol / HTTP Secure | Web protocols; HTTPS = HTTP encrypted inside TLS (TCP 80/443). |
| **ICMP** | Internet Control Message Protocol | IP's error/diagnostics protocol — powers ping and traceroute. |
| **IDS/IPS** | Intrusion Detection/Prevention System | Detects (alerts) / inline-blocks malicious traffic. |
| **IEEE** | Institute of Electrical and Electronics Engineers | Body that standards Ethernet (802.3) and Wi-Fi (802.11). |
| **IGP** | Interior Gateway Protocol | Routing *inside* an AS (OSPF, RIP, EIGRP). |
| **IMAP/POP3** | Internet Message Access Protocol / Post Office Protocol v3 | Keep mail on server & sync / download-and-delete email retrieval. |
| **IoT** | Internet of Things | Everyday devices with network connectivity and usually weak security. |
| **IP** | Internet Protocol | Layer-3 protocol providing logical addressing and routing. |
| **IPsec** | IP Security | Protocol suite encrypting/authenticating IP packets (VPNs). |
| **ISL** | Inter-Switch Link | Legacy Cisco VLAN-tagging protocol (superseded by 802.1Q). |
| **LACP** | Link Aggregation Control Protocol | Negotiates bundling multiple links into one logical link. |
| **LAN/WAN/MAN/PAN** | Local/Wide/Metropolitan/Personal Area Network | Networks by geographic scope: room, campus, city, world. |
| **L2/L3 switch** | Layer 2 / Layer 3 switch | MAC-forwarding switch / switch that can also route between VLANs. |
| **MAC** | Media Access Control | 48-bit hardware address of a NIC; used on the local LAN. |
| **MITM** | Man in the Middle | Attacker secretly relays/alters traffic between two parties. |
| **MPLS** | Multi-Protocol Label Switching | Carrier tech forwarding packets by short labels instead of IP lookup. |
| **MSTP** | Multiple Spanning Tree Protocol | Runs one STP instance for groups of VLANs (802.1s). |
| **MTU** | Maximum Transmission Unit | Largest payload per frame; Ethernet default 1500 bytes. |
| **NAC** | Network Access Control | Only healthy, authenticated devices get network access (e.g., ClearPass). |
| **NAT/PAT** | Network/Port Address Translation | Router rewrites private IPs (and ports) to public ones and back. |
| **NDP** | Neighbor Discovery Protocol | IPv6's replacement for ARP (over ICMPv6). |
| **NIC** | Network Interface Card | Hardware connecting a device to the network; holds the MAC. |
| **NS** | Name Server | DNS record naming the authoritative servers for a domain. |
| **OSI** | Open Systems Interconnection | 7-layer reference model of network communication. |
| **OSPF** | Open Shortest Path First | Link-state, Dijkstra-based routing protocol for enterprises. |
| **OUI** | Organizationally Unique Identifier | First 3 bytes of a MAC identifying the manufacturer. |
| **PDU** | Protocol Data Unit | The data unit name per layer: segment, packet, frame, bits. |
| **PoE** | Power over Ethernet | Delivers electrical power over Ethernet cable (af/at/bt standards). |
| **PSK** | Pre-Shared Key | The shared Wi-Fi password mode (WPA2-PSK). |
| **QoS** | Quality of Service | Prioritising traffic (voice over downloads) via marking/queuing. |
| **QUIC** | Quick UDP Internet Connections | HTTP/3's transport: reliable, encrypted protocol over UDP. |
| **RADIUS** | Remote Authentication Dial-In User Service | Central AAA server used by 802.1X/WPA-Enterprise. |
| **REST** | REpresentational State Transfer | API style using HTTP methods on URL-addressed resources. |
| **RFC** | Request for Comments | The numbered documents defining Internet standards (e.g., RFC 1918). |
| **RIP** | Routing Information Protocol | Legacy hop-count distance-vector routing protocol (max 15 hops). |
| **RSTP** | Rapid Spanning Tree Protocol | STP that converges in seconds instead of ~50 s (802.1w). |
| **RTT** | Round-Trip Time | Time for a packet to go to a destination and come back. |
| **SAE** | Simultaneous Authentication of Equals | WPA3's handshake replacing WPA2-PSK; resists offline cracking. |
| **SLAAC** | Stateless Address Autoconfiguration | IPv6 devices self-assign addresses from router advertisements. |
| **SMTP** | Simple Mail Transfer Protocol | Protocol for *sending* email (TCP 25/587). |
| **SNMP** | Simple Network Management Protocol | Monitoring/polling network devices (v3 is the secure version). |
| **SPF** | Shortest Path First (Dijkstra) | Link-state algorithm each OSPF router runs to build its route tree. |
| **SSH** | Secure Shell | Encrypted remote terminal (TCP 22); replaces Telnet. |
| **SSID** | Service Set Identifier | The Wi-Fi network's broadcast name. |
| **STP** | Spanning Tree Protocol | Blocks redundant L2 paths to prevent loops/broadcast storms. |
| **SVI** | Switched Virtual Interface | Virtual VLAN interface on an L3 switch used for inter-VLAN routing. |
| **TCP** | Transmission Control Protocol | Reliable, ordered, connection-oriented transport (web, email). |
| **TLS/SSL** | Transport Layer Security / Secure Sockets Layer | Encryption protocol securing HTTPS; SSL is the deprecated name. |
| **TTL** | Time To Live | IP field decremented per hop to kill routing loops; traceroute exploits it. |
| **UDP** | User Datagram Protocol | Fast, connectionless, unreliable transport (DNS, voice, gaming). |
| **URL** | Uniform Resource Locator | Full web address: scheme + host + path. |
| **USB** | Universal Serial Bus | Peripheral interface; also used for tethering (PAN). |
| **VLAN** | Virtual Local Area Network | Logical split of a switch into isolated broadcast domains (802.1Q). |
| **VLSM** | Variable Length Subnet Mask | Using different subnet sizes within one network to save addresses. |
| **VoIP** | Voice over IP | Voice calls carried as IP packets; needs low latency/jitter. |
| **VPN** | Virtual Private Network | Encrypted tunnel over a public network acting like a private link. |
| **Wi-Fi** | (brand name, from "wireless fidelity") | IEEE 802.11 wireless LAN family — Aruba/HPE's home turf. |
| **WPA2/WPA3** | Wi-Fi Protected Access 2/3 | Current Wi-Fi security standards; WPA3 adds SAE handshake. |
| **WWW** | World Wide Web | The collection of HTTP-served pages (not the same as "the Internet"). |

---

## Last-24-Hours Drill List ⭐

1. OSI layers + PDU names + one protocol per layer (Q7–Q9).
2. TCP vs UDP + 3-way handshake — be able to *draw* it (Q30–Q31).
3. Subnetting: do Q24's two examples on paper without looking.
4. "What happens when you type google.com" — 60–90 s, confident (Q39).
5. DHCP DORA, ARP steps, DNS resolution chain (Q26, Q13, Q40).
6. VLAN + trunk + inter-VLAN routing in 3 sentences (Q16).
7. One wireless answer: WPA3 vs WPA2, 2.4 vs 5 GHz (Q45–Q48).
8. HPE company facts: Juniper acquisition 2025, Aruba Central/Mist/ClearPass names (Section 0, Part I).
9. Troubleshooting methodology — layered approach + the ping-gateway→8.8.8.8→DNS sequence (Q57).
10. Abbreviations table — cover the right column and quiz yourself.

**Interview meta-tips:**
- If you don't know something: *"I haven't worked with that hands-on, but based on the name and layer, I'd guess…"* — reasoning aloud scores better than silence.
- Relate answers to devices: *"that's why the switch does X"* shows understanding, not memorisation.
- It's a fresher role: **clarity beats depth**. A clean, correct 60-second answer wins over a shaky 3-minute one.

Good luck! 🍀
