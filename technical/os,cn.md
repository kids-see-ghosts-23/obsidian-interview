# OS & Computer Networks — One-Shot Cheat Sheet

> You list **CCNA** on your resume — so expect at least 1–2 network questions. OS is usually light for a DA role (process vs thread, deadlock). Answer in the style below: 2–3 sentences, first person, confident.

---

## OS — 7 things that actually get asked

### 1. Process vs Thread
"**Process** is a program in execution with its own memory — isolated, heavyweight. **Threads** are lighter, share the process's memory, and communicate easily — but sharing memory means they can race on the same data."

### 2. Deadlock — 4 conditions (memorize: "**No C-H-A**"... better: Mutual Exclusion, Hold & Wait, No Preemption, Circular Wait)
> "A deadlock needs: **M**utual exclusion, **H**old and wait, **N**o preemption, and **C**ircular wait — all four together. I break it by preventing one: e.g., acquiring resources in a fixed order breaks circular wait."

### 3. Mutex vs Semaphore
"**Mutex** is a lock — only one thread holds it at a time, and only the owner releases it. **Semaphore** is a counter — a semaphore of value N allows N threads in; value 1 acts like a mutex."

### 4. Virtual memory / paging (one sentence each)
"Virtual memory lets processes think they have more RAM than exists, by moving rarely-used pages to disk. **Page fault** = the page you want isn't in RAM, so the OS fetches it from disk — frequent faults = thrashing = slow."

### 5. Concurrency vs Parallelism
"Concurrency is *managing* multiple tasks at once (interleaving, one core). Parallelism is *executing* them simultaneously (multiple cores)."

### 6. Deadlock vs Starvation
"Deadlock = processes stuck forever waiting on each other. Starvation = a process is ready but never gets scheduled — it waits forever while others keep getting picked."

### 7. Scheduling algorithms (just the names + one line)
"FCFS — first come, first served, simple. **SJF** — shortest job first, minimizes average wait. **Round Robin** — time slices, good for responsiveness."

---

## CN — the ones they'll hit (CCNA is on your resume)

### 1. OSI 7 layers — say this rhyme, then map
> **"Please Do Not Throw Sausage Pizza Away"**
> Physical → Data Link → Network → Transport → Session → Presentation → Application.

**Interview one-liner:** "Application — where protocols like HTTP live. Transport — TCP/UDP. Network — IP addressing and routing. Data link — switches and MAC addresses. Physical — cables and signals."

### 2. TCP vs UDP (the classic — say this table from memory)

| | TCP | UDP |
|---|---|---|
| Connection | 3-way handshake first | none — fire and forget |
| Reliability | guaranteed, ordered | no guarantee |
| Use cases | web, email, file transfer | video calls, gaming, DNS |

**One-liner:** "TCP trades speed for reliability — it establishes a connection and retransmits lost data. UDP just sends packets and hopes — fast, but lossy, which is why it's used for live video."

### 3. TCP 3-way handshake
"**SYN → SYN-ACK → ACK.** The client asks to connect, the server confirms, the client acknowledges. I know it because every HTTPS request starts with it."

### 4. HTTP vs HTTPS + status codes (memorize the important ones)
"HTTPS = HTTP **encrypted** with TLS — data can't be read in transit. Status codes: **2xx** success, **301/302** redirect, **400** bad request, **401** unauthenticated, **403** forbidden, **404** not found, **500** server error, **502** bad gateway."

### 5. DNS in one sentence
"DNS is the phonebook of the internet — it converts a domain like zs.com into an IP address, so your browser knows which server to talk to."

### 6. Key ports (3 seconds each — CCNA people know these)
- 80 HTTP · **443 HTTPS** · 22 SSH · 53 DNS · 3306 MySQL · 27017 MongoDB

### 7. Hub vs Switch vs Router
"**Hub** broadcasts to everyone — dumb. **Switch** sends to the right device using MAC addresses — smart, but within a network. **Router** connects different networks and routes using IP addresses — that's what connects you to the internet."

### 8. LAN vs WAN
"LAN is a local network — your office, high speed. WAN spans cities/countries — the internet is the biggest WAN."

### 9. IPv4 vs IPv6 + private IPs
"IPv4 is 32-bit — 4.3 billion addresses, which is why we ran out. IPv6 is 128-bit — practically unlimited. **Private IPs** (192.168.x.x, 10.x.x.x) are internal and not routable on the internet — NAT translates them to public ones."

### 10. Subnetting — the ONLY formula you need
> **"Hosts per subnet = 2^(32 − prefix) − 2"**

Example: `/24` → 2^(32−24) − 2 = **254 usable hosts**. The −2 is network address + broadcast address. If asked "how many hosts in a /26" → 2^6 − 2 = 62. That one formula answers 90% of subnetting questions.

### 11. Firewall in one line
"Firewall filters traffic based on rules — it decides what's allowed in and out of a network, using IPs and ports."

---

## The 3 you MUST nail if anything comes up (pick your CCNA story)

1. TCP vs UDP (with a use case each)
2. OSI layers (the rhyme)
3. The subnet formula (hosts = 2^(32−prefix) − 2)

Everything else in this file is a one-liner backup — skim, don't stress.