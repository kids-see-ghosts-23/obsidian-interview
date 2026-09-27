# Computer Networks — Complete Interview Guide

> Covers OSI model, TCP/IP, HTTP, DNS, IP addressing, and all networking concepts asked in interviews. Includes the famous "What happens when you type a URL" question.

---

## Table of Contents
1. [Networking Fundamentals](#1-networking-fundamentals)
2. [OSI Model](#2-osi-model)
3. [TCP/IP Model](#3-tcpip-model)
4. [Physical & Data Link Layer](#4-physical--data-link-layer)
5. [Network Layer (IP)](#5-network-layer-ip)
6. [Transport Layer (TCP/UDP)](#6-transport-layer-tcpudp)
7. [Application Layer](#7-application-layer)
8. [HTTP Deep Dive](#8-http-deep-dive)
9. [DNS](#9-dns)
10. [Security](#10-security)
11. [Top 30 Interview Questions & Answers](#11-top-30-interview-questions)

---

## 1. Networking Fundamentals

### What is a Computer Network?
Two or more computers connected to share resources and communicate.

### Types of Networks:
```
PAN   (Personal Area Network)     → Bluetooth, USB (< 10m)
LAN   (Local Area Network)        → Home/Office WiFi, Ethernet
MAN   (Metropolitan Area Network) → City-wide cable TV
WAN   (Wide Area Network)         → Internet, MPLS
VPN   (Virtual Private Network)   → Encrypted tunnel over public network
```

### Key Terms:
```
Bandwidth:    Maximum data transfer rate (bits per second)
Latency:      Time for data to travel from source to destination
Throughput:   Actual data transferred per unit time (≤ bandwidth)
Jitter:      Variation in latency
Packet:       Unit of data at network layer
Frame:        Unit of data at data link layer
Segment:      Unit of data at transport layer (TCP)
```

---

## 2. OSI Model

### The 7 Layers (Top to Bottom):

```
┌─────────────────────────────────────────────────┐
│ Layer 7: Application                            │
│ What: User-facing protocols                      │
│ Examples: HTTP, HTTPS, FTP, SMTP, DNS, SSH      │
│ Data: Data                                       │
├─────────────────────────────────────────────────┤
│ Layer 6: Presentation                           │
│ What: Data formatting, encryption, compression  │
│ Examples: SSL/TLS, JPEG, ASCII, MPEG            │
│ Data: Formatted Data                             │
├─────────────────────────────────────────────────┤
│ Layer 5: Session                                 │
│ What: Establishes, manages, terminates sessions │
│ Examples: NetBIOS, RPC, PPTP                    │
│ Data: Data                                       │
├─────────────────────────────────────────────────┤
│ Layer 4: Transport                               │
│ What: End-to-end communication, flow control    │
│ Examples: TCP, UDP                               │
│ Data: Segment                                    │
├─────────────────────────────────────────────────┤
│ Layer 3: Network                                 │
│ What: Routing, logical addressing               │
│ Examples: IP, ICMP, ARP, Router                 │
│ Data: Packet                                     │
├─────────────────────────────────────────────────┤
│ Layer 2: Data Link                               │
│ What: Physical addressing, error detection      │
│ Examples: Ethernet, WiFi (802.11), MAC address  │
│ Data: Frame                                      │
├─────────────────────────────────────────────────┤
│ Layer 1: Physical                                │
│ What: Bits on the wire, electrical signals      │
│ Examples: Cables, Hubs, Repeaters, USB          │
│ Data: Bits (0s and 1s)                           │
└─────────────────────────────────────────────────┘
```

### Data Encapsulation:
```
Application Layer:     [Data]
                       ↓
Presentation Layer:    [Data] (formatted/encrypted)
                       ↓
Session Layer:         [Data] (with session info)
                       ↓
Transport Layer:       [Header][Data] → Segment
                       ↓
Network Layer:         [Header][Data] → Packet
                       ↓
Data Link Layer:       [Header][Data][Trailer] → Frame
                       ↓
Physical Layer:        [1011010011010...] → Bits
```

### Mnemonic (Top to Bottom):
**"All People Seem To Need Data Processing"**
1. Application
2. Presentation
3. Session
4. Transport
5. Network
6. Data Link
7. Physical

### Mnemonic (Bottom to Top):
**"Please Do Not Throw Sausage Pizza Away"**
1. Physical
2. Data Link
3. Network
4. Transport
5. Session
6. Presentation
7. Application

### Layer Details:

#### Layer 7 — Application:
- Where user applications live
- Protocols: HTTP, HTTPS, FTP, SMTP, IMAP, DNS, SSH, Telnet
- The layer you interact with most

#### Layer 6 — Presentation:
- Data translation (ASCII ↔ EBCDIC)
- Encryption/Decryption (SSL/TLS operates here conceptually)
- Compression (ZIP, JPEG)

#### Layer 5 — Session:
- Manages sessions (connections) between applications
- Establishes, maintains, terminates dialogues
- Synchronization (checkpoints in large transfers)

#### Layer 4 — Transport:
- End-to-end communication
- Segmentation and reassembly
- Flow control and error correction
- TCP (reliable) and UDP (fast)

#### Layer 3 — Network:
- Routing (finding the best path)
- Logical addressing (IP addresses)
- Devices: Routers, Layer 3 Switches
- Protocols: IP, ICMP, OSPF, BGP

#### Layer 2 — Data Link:
- Physical addressing (MAC addresses)
- Error detection (CRC, checksums)
- Framing (adding headers/trailers)
- Devices: Switches, Bridges
- Protocols: Ethernet, WiFi (802.11), PPP, ARP

#### Layer 1 — Physical:
- Bits on the wire
- Electrical signals, light pulses, radio waves
- Devices: Hubs, Repeaters, Cables, NICs

---

## 3. TCP/IP Model

### The 4 Layers:
```
┌────────────────────┐
│ Application        │ (combines OSI layers 5, 6, 7)
├────────────────────┤
│ Transport          │ (TCP, UDP)
├────────────────────┤
│ Internet           │ (IP, ICMP, routing)
├────────────────────┤
│ Network Access     │ (combines OSI layers 1, 2)
└────────────────────┘
```

### OSI vs TCP/IP:
```
OSI (7 layers)          TCP/IP (4 layers)
Application        →    Application
Presentation      →    Application
Session           →    Application
Transport         →    Transport
Network           →    Internet
Data Link         →    Network Access
Physical          →    Network Access
```

### Why OSI didn't win:
- Too complex (7 layers)
- Too theoretical (session/presentation layers rarely separate in practice)
- TCP/IP was already implemented first
- Industry adopted TCP/IP (the internet runs on it)

---

## 4. Physical & Data Link Layer

### MAC Address:
```
48-bit (6 bytes) hardware address burned into NIC

Example: 00:1A:2B:3C:4D:5E
├── First 3 bytes: Manufacturer ID (OUI)
└── Last 3 bytes: Device ID

Used for: Local network communication (same LAN)
ARP resolves: IP address → MAC address
```

### ARP (Address Resolution Protocol):
```
Problem: You know the IP address, but need the MAC address

How it works:
1. Host A knows Host B's IP (192.168.1.10) but not MAC
2. Host A broadcasts ARP request: "Who has 192.168.1.10?"
3. All hosts on the LAN receive the broadcast
4. Host B replies: "I have it, my MAC is AA:BB:CC:DD:EE:FF"
5. Host A caches the mapping (ARP cache)

ARP Cache: IP → MAC mapping stored in memory (expires after ~15 min)
```

### Ethernet Frame:
```
┌────────┬────────┬──────┬──────────┬─────┬─────┐
│Preamble│Dest MAC│Src MAC│EtherType │Data │ CRC │
│ 8 bytes│6 bytes │6 bytes│ 2 bytes  │46-  │4 bytes│
│        │        │       │          │1500B│     │
└────────┴────────┴──────┴──────────┴─────┴─────┘

MTU (Maximum Transmission Unit): 1500 bytes (Ethernet)
If data > 1500 bytes → fragmentation at IP layer
```

### Switch vs Hub:
```
Hub (Layer 1):
├── Broadcasts to ALL ports
├── No intelligence — just repeats signal
├── Collisions possible
└── Obsolete

Switch (Layer 2):
├── Learns MAC addresses via source MAC
├── Forwards frames only to the correct port
├── Reduces collisions (separate collision domains)
├── Uses MAC address table
└── Standard in modern networks
```

### VLAN (Virtual LAN):
```
Physically one network, logically split into multiple networks

Without VLAN:
┌──────────────────────────────┐
│  Switch                       │
│  All devices on same network  │
└──────────────────────────────┘

With VLAN:
┌──────────────────────────────┐
│  Switch                       │
│  VLAN 10: HR devices          │
│  VLAN 20: Engineering devices │
│  VLAN 30: Management devices  │
└──────────────────────────────┘

Benefits: Security (isolation), reduced broadcast traffic, flexibility
```

---

## 5. Network Layer (IP)

### IPv4 Address:
```
32-bit address written as 4 octets (dotted decimal)

Example: 192.168.1.10

Binary: 11000000.10101000.00000001.00001010

Total IPv4 addresses: 2^32 ≈ 4.3 billion (not enough!)
```

### IP Address Classes:
```
Class A: 1.0.0.0 to 126.255.255.255     (/8)   — Large networks
Class B: 128.0.0.0 to 191.255.255.255   (/16)  — Medium networks
Class C: 192.0.0.0 to 223.255.255.255   (/24)  — Small networks
Class D: 224.0.0.0 to 239.255.255.255          — Multicast
Class E: 240.0.0.0 to 255.255.255.255          — Reserved
```

### CIDR (Classless Inter-Domain Routing):
```
/24 means 24 bits for network, 8 bits for hosts

192.168.1.0/24
├── Network: 192.168.1.0
├── Hosts: 192.168.1.1 to 192.168.1.254
├── Broadcast: 192.168.1.255
└── Usable hosts: 254 (2^8 - 2)

/16 means 16 bits for network, 16 bits for hosts
├── Usable hosts: 65,534 (2^16 - 2)

Subnet mask: 255.255.255.0 = /24
```

### Subnetting:
```
Given: 192.168.1.0/24
Need: 4 subnets

/24 → /26 (borrow 2 bits for 4 subnets)

Subnet 1: 192.168.1.0/26   (hosts: 1-62)
Subnet 2: 192.168.1.64/26  (hosts: 65-126)
Subnet 3: 192.168.1.128/26 (hosts: 129-190)
Subnet 4: 192.168.1.192/26 (hosts: 193-254)

Each subnet: 64 addresses, 62 usable hosts
```

### Private IP Ranges (RFC 1918):
```
Class A: 10.0.0.0 to 10.255.255.255      (10.0.0.0/8)
Class B: 172.16.0.0 to 172.31.255.255     (172.16.0.0/12)
Class C: 192.168.0.0 to 192.168.255.255   (192.168.0.0/16)

These are NOT routable on the internet — used within private networks
NAT translates private → public for internet access
```

### IPv6:
```
128-bit address (340 undecillion addresses!)

Written in hexadecimal, colon-separated:
2001:0db8:85a3:0000:0000:8a2e:0370:7334

Benefits:
├── Huge address space (no more NAT needed!)
├── Built-in security (IPsec)
├── Simpler header (faster routing)
├── No broadcast (uses multicast instead)
└── Auto-configuration (SLAAC)
```

### NAT (Network Address Translation):
```
Translates private IP addresses to public IP address

Private Network:               Internet:
PC1: 192.168.1.2:5000         ──→  Public IP: 203.0.113.5
PC2: 192.168.1.3:5000         ──→  (same public IP, different port)
          │                              │
          └──── NAT Router ──────────────┘

NAT Table:
┌──────────────────────────┬─────────────────────────┐
│ Private IP:Port          │ Public IP:Port           │
├──────────────────────────┼─────────────────────────┤
│ 192.168.1.2:5000        │ 203.0.113.5:40001       │
│ 192.168.1.3:5000        │ 203.0.113.5:40002       │
└──────────────────────────┴─────────────────────────┘

Types: Static NAT (1:1), Dynamic NAT, PAT (Port Address Translation)
```

### Routing:
```
Static Routing: Admin manually configures routes
├── Simple, no overhead
├── Doesn't adapt to changes
└── Good for small networks

Dynamic Routing: Routers learn routes automatically
├── OSPF (Open Shortest Path First) — link-state, intra-AS
├── BGP (Border Gateway Protocol) — path-vector, inter-AS (internet backbone)
├── RIP (Routing Information Protocol) — distance-vector (outdated)
└── EIGRP — Cisco proprietary

Routing Table:
┌────────────┬────────────┬──────────┬───────────┐
│ Destination│ Next Hop   │ Interface│ Metric    │
├────────────┼────────────┼──────────┼───────────┤
│ 10.0.0.0/8 │ 192.168.1.1│ eth0     │ 20        │
│ 172.16.0.0 │ 192.168.1.2│ eth1     │ 30        │
└────────────┴────────────┴──────────┴───────────┘
```

---

## 6. Transport Layer (TCP/UDP)

### TCP (Transmission Control Protocol):
```
Reliable, ordered, connection-oriented

Features:
├── 3-way handshake (connection establishment)
├── Sequence numbers (ordering)
├── Acknowledgments (reliability)
├── Retransmission (error recovery)
├── Flow control (window size)
├── Congestion control (slow start, AIMD)
└── Checksums (error detection)

Header: 20-60 bytes
```

### TCP 3-Way Handshake:
```
Client                          Server
  │                               │
  │──── SYN (seq=x) ────────────→│  (1) Client wants to connect
  │                               │
  │←─── SYN-ACK (seq=y, ack=x+1) │  (2) Server agrees
  │                               │
  │──── ACK (ack=y+1) ──────────→│  (3) Client confirms
  │                               │
  │        Connection Established  │
```

### TCP 4-Way Termination:
```
Client                          Server
  │                               │
  │──── FIN ─────────────────────→│  (1) Client wants to close
  │                               │
  │←─── ACK ──────────────────────│  (2) Server acknowledges
  │                               │
  │←─── FIN ──────────────────────│  (3) Server ready to close
  │                               │
  │──── ACK ─────────────────────→│  (4) Client confirms
  │                               │
  │     TIME_WAIT (2MSL)          │
  │     Connection Closed          │
```

### TCP Flow Control:
```
Problem: Fast sender can overwhelm slow receiver

Solution: Sliding Window Protocol
├── Receiver advertises window size (buffer space available)
├── Sender sends at most window_size bytes before waiting for ACK
├── If receiver's buffer is full → window size = 0 → sender stops
└── Window size adjusts dynamically based on network conditions
```

### TCP Congestion Control:
```
Problem: Too many senders → network overwhelmed

Algorithms:
1. Slow Start: Start with window=1, double each RTT
2. Congestion Avoidance: Linear increase after threshold
3. Fast Retransmit: Retransmit after 3 duplicate ACKs
4. Fast Recovery: Don't go back to slow start

                 cwnd
                  │      Congestion Avoidance
                  │     ╱
Threshold ─────── │────╱
                  │   ╱
                  │  ╱ Slow Start
                  │ ╱
                  │╱
                  └──────────── Time
```

### UDP (User Datagram Protocol):
```
Unreliable, unordered, connectionless

Features:
├── No connection establishment (no handshake)
├── No acknowledgments
├── No retransmission
├── No flow/congestion control
├── Checksums (optional)
└── Fast, low overhead

Header: 8 bytes (fixed)

Use cases: DNS, video streaming, VoIP, gaming, DHCP
```

### TCP vs UDP:
| Feature | TCP | UDP |
|---------|-----|-----|
| Connection | Connection-oriented | Connectionless |
| Reliability | Guaranteed delivery | Best-effort |
| Ordering | Ordered | Unordered |
| Speed | Slower (overhead) | Faster (minimal overhead) |
| Header size | 20-60 bytes | 8 bytes |
| Flow control | Yes | No |
| Congestion control | Yes | No |
| Use cases | Web, email, file transfer | DNS, streaming, gaming, VoIP |

---

## 7. Application Layer

### HTTP (HyperText Transfer Protocol):
See Section 8 for deep dive.

### HTTPS (HTTP Secure):
```
HTTP + TLS/SSL encryption

Handshake:
1. Client sends supported cipher suites
2. Server picks one, sends certificate
3. Client verifies certificate (CA chain)
4. Key exchange (asymmetric → symmetric)
5. Encrypted communication with symmetric key

Why symmetric? Asymmetric is slow — use it only for key exchange
```

### FTP (File Transfer Protocol):
```
Two connections:
├── Control connection (port 21) — commands
└── Data connection (port 20) — file transfer

Modes: Active (server connects to client) or Passive (client connects to server)
Problem: Unencrypted (use SFTP instead)
```

### SMTP (Simple Mail Transfer Protocol):
```
Used to SEND email (client → server, server → server)

Port 587 (submission) or 25 (server-to-server)

Flow:
User → SMTP Client → Mail Server → SMTP → Recipient's Mail Server
```

### IMAP vs POP3:
```
IMAP (port 143):
├── Emails stay on server
├── Can access from multiple devices
├── Syncs state across devices
└── More common today

POP3 (port 110):
├── Downloads emails to local device
├── Removes from server after download
├── Single-device access
└── Outdated
```

### SSH (Secure Shell):
```
Encrypted remote access (port 22)

Replaces Telnet (port 23) which is unencrypted

Features:
├── Remote command execution
├── File transfer (SCP, SFTP)
├── Port forwarding (tunneling)
└── Key-based authentication (more secure than passwords)
```

### DHCP (Dynamic Host Configuration Protocol):
```
Automatically assigns IP addresses to devices

Process (DORA):
1. Discover: Client broadcasts "I need an IP"
2. Offer: Server offers an IP
3. Request: Client requests the offered IP
4. Acknowledge: Server confirms the assignment

Provides: IP, subnet mask, default gateway, DNS servers
```

### ICMP (Internet Control Message Protocol):
```
Used for diagnostics and error reporting

Tools:
├── ping — tests connectivity (ICMP Echo Request/Reply)
├── traceroute — traces path to destination (TTL exceeded messages)

Common messages:
├── Echo Request/Reply (ping)
├── Destination Unreachable
├── Time Exceeded (traceroute)
└── Redirect
```

---

## 8. HTTP Deep Dive

### HTTP Methods:
```
GET      → Retrieve data (read-only, idempotent, safe)
POST     → Create new resource (not idempotent)
PUT      → Update/replace entire resource (idempotent)
PATCH    → Partial update of resource (not idempotent)
DELETE   → Delete resource (idempotent)
HEAD     → Like GET but returns only headers (no body)
OPTIONS  → Returns allowed methods for a resource
```

### Idempotent:
Same request multiple times = same result. GET, PUT, DELETE are idempotent. POST is not.

### HTTP Status Codes:
```
1xx — Informational
├── 100 Continue
├── 101 Switching Protocols

2xx — Success
├── 200 OK
├── 201 Created
├── 204 No Content

3xx — Redirection
├── 301 Moved Permanently (SEO-friendly)
├── 302 Found (temporary redirect)
├── 304 Not Modified (cached version)

4xx — Client Error
├── 400 Bad Request
├── 401 Unauthorized (not authenticated)
├── 403 Forbidden (authenticated but not authorized)
├── 404 Not Found
├── 405 Method Not Allowed
├── 429 Too Many Requests (rate limiting)

5xx — Server Error
├── 500 Internal Server Error
├── 502 Bad Gateway
├── 503 Service Unavailable
├── 504 Gateway Timeout
```

### HTTP Headers:
```
Request Headers:
├── Host: example.com
├── User-Agent: Mozilla/5.0 ...
├── Accept: text/html, application/json
├── Accept-Language: en-US
├── Authorization: Bearer <token>
├── Cookie: session=abc123
├── Content-Type: application/json
├── Content-Length: 1234
└── Cache-Control: no-cache

Response Headers:
├── Content-Type: text/html; charset=utf-8
├── Content-Length: 5678
├── Set-Cookie: session=xyz789; HttpOnly; Secure
├── Cache-Control: max-age=3600
├── ETag: "33a64df551425fcc55e4d42a148795d9f25f89d4"
├── Location: https://example.com/new-page
└── Access-Control-Allow-Origin: *
```

### HTTP/1.0 vs HTTP/1.1 vs HTTP/2 vs HTTP/3:
```
HTTP/1.0:
├── New TCP connection for each request
├── No persistent connections
└── Slow

HTTP/1.1:
├── Persistent connections (keep-alive)
├── Pipelining (send multiple requests without waiting)
├── Host header (virtual hosting)
└── Chunked transfer encoding

HTTP/2:
├── Multiplexing (multiple requests on single connection)
├── Header compression (HPACK)
├── Server push (send resources before client asks)
├── Binary protocol (not text-based)
└── Stream prioritization

HTTP/3:
├── Uses QUIC (built on UDP) instead of TCP
├── No head-of-line blocking
├── Faster connection establishment (0-RTT)
├── Built-in encryption (TLS 1.3)
└── Better for mobile (connection migration)
```

### Cookies:
```
Small data stored by browser, sent with every request to that domain

Set by server: Set-Cookie header
Sent by browser: Cookie header

Types:
├── Session cookies (deleted when browser closes)
├── Persistent cookies (have expiry date)
├── HttpOnly (can't be accessed by JavaScript — prevents XSS)
├── Secure (only sent over HTTPS)
└── SameSite (CSRF protection: Strict, Lax, None)
```

### Caching:
```
Browser Cache:
├── Expires header — "use this until this date"
├── Cache-Control — "max-age=3600" (cache for 1 hour)
├── ETag — "if unchanged, use cached version"
└── Last-Modified — "if not modified since, use cache"

Cache-Control directives:
├── no-cache — must validate with server before using
├── no-store — don't cache at all
├── max-age=3600 — cache for 1 hour
├── public — anyone can cache (CDN, browser)
└── private — only browser can cache (not CDN)

CDN Cache:
├── Content Delivery Network
├── Copies content to edge servers worldwide
├── Users get content from nearest server
└── Reduces latency and bandwidth
```

### REST API:
```
REpresentational State Transfer — architectural style for APIs

Principles:
├── Stateless (each request has all info needed)
├── Client-Server (separation of concerns)
├── Cacheable (responses can be cached)
├── Uniform Interface (consistent URLs and methods)
└── Layered System (client can't tell if connected to end server)

Resource naming:
GET    /api/users          → list all users
GET    /api/users/123      → get user 123
POST   /api/users          → create new user
PUT    /api/users/123      → update user 123
DELETE /api/users/123      → delete user 123
GET    /api/users/123/posts → get posts by user 123

JSON response:
{
    "id": 123,
    "name": "Karan",
    "email": "karan@mail.com"
}
```

---

## 9. DNS

### What is DNS?
Domain Name System — translates human-readable domain names to IP addresses.

### DNS Resolution Process:
```
1. Browser cache → check if IP is cached
2. OS cache → check hosts file and OS cache
3. Router cache → check router's DNS cache
4. ISP DNS server → recursive resolver
5. Root DNS servers → "ask .com server"
6. TLD DNS servers → "ask example.com server"
7. Authoritative DNS server → returns IP
8. Result cached at each level

Full flow:
you.com → browser cache → OS cache → ISP DNS → root (.) → .com TLD → authoritative → 93.184.216.34
```

### DNS Record Types:
```
A       → Domain name → IPv4 address
AAAA    → Domain name → IPv6 address
CNAME   → Domain name → another domain name (alias)
MX      → Domain name → mail server
NS      → Domain name → DNS server
TXT     → Text information (SPF, DKIM for email security)
SRV     → Service location
PTR     → IP address → domain name (reverse DNS)
SOA     → Start of Authority (zone info)
```

### Example DNS Records for example.com:
```
example.com.     A       93.184.216.34
example.com.     MX      mail.example.com
www.example.com. CNAME   example.com
example.com.     NS      ns1.exampledns.com
```

### DNS Caching:
```
Browser cache → OS cache → Router cache → ISP cache → Recursive resolver cache

TTL (Time To Live): How long to cache a record (set by authoritative server)

Common issue: DNS propagation delay when changing records (up to 48 hours)
```

---

## 10. Security

### SSL/TLS:
```
TLS 1.3 (current):
├── 1-RTT handshake (faster than TLS 1.2's 2-RTT)
├── Only 5 cipher suites (simplified)
├── Forward secrecy by default
└── Encrypted handshake

Certificate:
├── Issued by Certificate Authority (CA)
├── Contains: domain name, public key, validity, CA signature
├── Browser verifies: CA signature → trusted CA → domain match
└── Let's Encrypt: free certificates
```

### Common Attacks:
```
DDoS (Distributed Denial of Service):
├── Overwhelm server with traffic
├── Mitigation: CDN, rate limiting, traffic filtering
└── Examples: SYN flood, amplification attacks

Man-in-the-Middle (MITM):
├── Attacker intercepts communication
├── Mitigation: HTTPS, certificate pinning
└── Can happen on public WiFi

SQL Injection:
├── Malicious SQL in user input
├── Mitigation: parameterized queries, ORM
└── Example: ' OR 1=1 --

XSS (Cross-Site Scripting):
├── Inject malicious JavaScript into web pages
├── Mitigation: input sanitization, CSP, HttpOnly cookies
└── Stored XSS, Reflected XSS, DOM-based XSS

CSRF (Cross-Site Request Forgery):
├── Trick user into making unwanted requests
├── Mitigation: CSRF tokens, SameSite cookies
└── Example: Fake form submission on banking site
```

---

## 11. Top 30 Interview Questions & Answers

**Q1: What happens when you type google.com in a browser?**
> 1. **DNS Resolution:** Browser checks cache → OS cache → ISP DNS → root servers → .com TLD → authoritative DNS → returns IP (142.250.80.46)
> 2. **TCP Handshake:** SYN → SYN-ACK → ACK (3-way handshake to port 443)
> 3. **TLS Handshake:** Certificate verification, key exchange, encrypted session established
> 4. **HTTP Request:** GET / HTTP/1.1 with headers (Host, User-Agent, Accept, etc.)
> 5. **Server Processing:** Load balancer → web server → application server → database → response
> 6. **HTTP Response:** 200 OK with HTML, CSS, JS, images
> 7. **Rendering:** Browser parses HTML, builds DOM, fetches resources, paints pixels
> 8. **Connection Kept Alive:** HTTP/1.1 keep-alive for subsequent requests

**Q2: What is the difference between TCP and UDP?**
> TCP: reliable, ordered, connection-oriented, slower. Used for web, email, file transfer. UDP: unreliable, unordered, connectionless, faster. Used for DNS, streaming, gaming, VoIP. TCP guarantees delivery; UDP sends and forgets.

**Q3: What is the OSI model? Explain each layer.**
> 7-layer model for network communication: Physical (bits on wire), Data Link (frames, MAC addresses), Network (packets, IP addresses, routing), Transport (segments, TCP/UDP, end-to-end), Session (connection management), Presentation (encryption, compression), Application (user protocols like HTTP).

**Q4: What is HTTP? Explain the request-response model.**
> HTTP is a stateless, application-layer protocol for web communication. Client sends a request (method + URL + headers + body), server sends a response (status code + headers + body). Stateless means each request is independent — server doesn't remember previous requests (cookies solve this).

**Q5: What is the difference between HTTP and HTTPS?**
> HTTPS = HTTP + TLS encryption. Data is encrypted in transit, preventing eavesdropping and tampering. HTTPS uses port 443; HTTP uses port 80. All modern browsers show "Not Secure" for HTTP. HTTPS is mandatory for handling sensitive data.

**Q6: What are HTTP status codes? Give examples.**
> 1xx: informational, 2xx: success (200 OK, 201 Created), 3xx: redirection (301 Moved Permanently, 304 Not Modified), 4xx: client error (400 Bad Request, 401 Unauthorized, 403 Forbidden, 404 Not Found), 5xx: server error (500 Internal Server Error, 502 Bad Gateway, 503 Service Unavailable).

**Q7: What is a TCP 3-way handshake?**
> Client sends SYN → Server responds with SYN-ACK → Client sends ACK. This establishes a reliable connection. The SYN packet initiates, SYN-ACK acknowledges and initiates, ACK confirms. Three steps ensure both sides are ready.

**Q8: What is DNS and how does it work?**
> DNS translates domain names to IP addresses. Process: browser cache → OS cache → ISP DNS resolver → root servers → TLD servers (.com) → authoritative server → returns IP. Results are cached at each level with TTL (time to live).

**Q9: What is the difference between TCP's flow control and congestion control?**
> **Flow control:** prevents sender from overwhelming receiver (uses sliding window based on receiver's buffer). **Congestion control:** prevents sender from overwhelming the network (uses slow start, AIMD based on network conditions). Flow control is end-to-end; congestion control considers the entire network path.

**Q10: What is a socket?**
> An endpoint for communication — identified by IP address + port number. A socket pair (source IP:port, destination IP:port) uniquely identifies a connection. Example: your browser opens a socket to 142.250.80.46:443 to connect to Google.

**Q11: What is the difference between a hub, switch, and router?**
> **Hub:** Layer 1, broadcasts to all ports (obsolete). **Switch:** Layer 2, forwards frames based on MAC addresses (uses MAC table). **Router:** Layer 3, forwards packets based on IP addresses (uses routing table, connects different networks).

**Q12: What is ARP?**
> Address Resolution Protocol — maps IP addresses to MAC addresses on a local network. When a host knows the IP but needs the MAC, it broadcasts an ARP request. The owner of that IP replies with its MAC. Result is cached in the ARP table.

**Q13: What is NAT?**
> Network Address Translation — translates private IP addresses to public IP addresses. Allows multiple devices on a private network to share a single public IP. The NAT router maintains a translation table (private IP:port → public IP:port).

**Q14: What is the difference between HTTP GET and POST?**
> GET retrieves data, parameters in URL, bookmarkable, cached, idempotent. POST sends data in body, not bookmarkable, not cached, not idempotent, used for creating resources.

**Q15: What is a CDN?**
> Content Delivery Network — geographically distributed servers that cache content close to users. Reduces latency, handles traffic spikes, provides DDoS protection. Examples: Cloudflare, AWS CloudFront, Akamai.

**Q16: What is the difference between HTTP/1.1 and HTTP/2?**
> HTTP/2 supports multiplexing (multiple requests on one connection), header compression (HPACK), server push, binary framing. HTTP/1.1 uses text-based protocol, one request per connection (with pipelining), no header compression.

**Q17: What is REST API?**
> An architectural style for APIs using HTTP methods. Resources identified by URLs. Stateless (each request has all context). Uses JSON for data format. Standard methods: GET (read), POST (create), PUT (update), DELETE (remove).

**Q18: What is a cookie vs session vs token?**
> **Cookie:** Small data stored in browser, sent with every request. **Session:** Server-side storage, identified by session ID in cookie. **Token (JWT):** Self-contained, encoded data in header, no server-side storage needed. Cookies are for simple data; sessions for server state; tokens for stateless auth.

**Q19: What is the difference between HTTP and WebSocket?**
> HTTP: request-response, client initiates, stateless. WebSocket: full-duplex, bidirectional, persistent connection. HTTP for standard web browsing; WebSocket for real-time apps (chat, live updates, gaming).

**Q20: What is TCP congestion control?**
> Algorithms to prevent network overload. Slow start (exponential growth until threshold), congestion avoidance (linear growth), fast retransmit (retransmit on 3 duplicate ACKs), fast recovery (avoid returning to slow start). AIMD (Additive Increase, Multiplicative Decrease).

**Q21: What is subnetting and why is it used?**
> Dividing a large network into smaller sub-networks. Benefits: reduces broadcast traffic, improves security (isolation), better IP address utilization. Example: 192.168.1.0/24 split into 4 subnets of /26 each (62 usable hosts per subnet).

**Q22: What is the difference between symmetric and asymmetric encryption?**
> **Symmetric:** same key encrypts and decrypts (AES, DES). Fast, used for bulk data. **Asymmetric:** public key encrypts, private key decrypts (RSA, ECC). Slow, used for key exchange and digital signatures. TLS uses both: asymmetric for key exchange, symmetric for data.

**Q23: What is a SYN flood attack?**
> A DDoS attack where attacker sends many SYN packets without completing the handshake. Server allocates resources for half-open connections, eventually running out. Mitigation: SYN cookies, increasing backlog, rate limiting.

**Q24: What is the difference between a process and a connection in networking?**
> A process is a running program. A connection is a communication channel between two endpoints (sockets). One process can have multiple connections; one connection belongs to one process per side.

**Q25: What is a reverse proxy?**
> A server that sits in front of backend servers and forwards client requests. Benefits: load balancing, SSL termination, caching, security (hides backend), DDoS protection. Examples: Nginx, HAProxy, AWS ALB.

**Q26: What is the difference between TCP's slow start and congestion avoidance?**
> **Slow start:** exponential growth (window doubles each RTT) until threshold. **Congestion avoidance:** linear growth (window increases by 1 per RTT) after threshold. The threshold starts at a high value and decreases when loss is detected.

**Q27: What is the difference between a public and private IP address?**
> **Public IP:** unique, routable on the internet, assigned by ISP. **Private IP:** not routable on internet, used within local networks (10.x.x.x, 172.16-31.x.x, 192.168.x.x). NAT translates private to public for internet access.

**Q28: What is QoS (Quality of Service)?**
> Mechanisms to prioritize certain network traffic. Used for real-time applications (VoIP, video) that need low latency. Methods: traffic shaping, packet marking (DSCP), priority queuing, bandwidth allocation.

**Q29: What is the difference between a router and a gateway?**
> A **router** forwards packets between different networks based on IP addresses. A **gateway** is a node that connects two different networks (can be a router, firewall, or proxy). The default gateway is the router that connects your local network to the internet.

**Q30: What is the difference between HTTPS and TLS?**
> HTTPS is HTTP over TLS. TLS (Transport Layer Security) is the encryption protocol; HTTPS is the application protocol that uses TLS. TLS handles: certificate verification, key exchange, encryption, integrity checking. HTTPS is just HTTP running inside a TLS tunnel.

---

## Quick Reference: Ports to Remember

```
Port    Service         Protocol
────    ───────         ────────
20/21   FTP             TCP
22      SSH             TCP
23      Telnet          TCP
25      SMTP            TCP
53      DNS             TCP/UDP
67/68   DHCP            UDP
80      HTTP            TCP
110     POP3            TCP
143     IMAP            TCP
443     HTTPS           TCP
993     IMAPS           TCP
3306    MySQL           TCP
5432    PostgreSQL      TCP
6379    Redis           TCP
8080    HTTP Alt        TCP
```

---

*This covers ~95% of networking questions asked in interviews. Focus on OSI model, TCP/UDP, HTTP, and the "What happens when you type a URL" question — they're asked in almost every interview.*
