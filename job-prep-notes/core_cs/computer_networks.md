# Computer Networks

## Table of Contents

- [OSI vs TCP/IP](#osi-vs-tcpip)
- [TCP vs UDP](#tcp-vs-udp)
- [TCP three-way handshake (walkthrough)](#tcp-three-way-handshake-walkthrough)
- [Flow and congestion control](#flow-and-congestion-control)
- [HTTP/HTTPS, DNS](#httphttps-dns)
- [The "type a URL and press Enter" walkthrough (memorize this)](#the-type-a-url-and-press-enter-walkthrough-memorize-this)
- [Sockets](#sockets)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


Networking questions - TCP handshakes, HTTP, DNS, sockets - appear in 15-20 LPA interviews at product companies and in backend roles. Interviewers test understanding of what actually happens when a browser loads a page. Think of the network as the postal system: layers are like sorting offices, each one only caring about its own job — addressing, routing, or delivery confirmation.

## OSI vs TCP/IP

- **OSI (7 layers)**: Physical, Data Link, Network, Transport, Session, Presentation, Application.
- **TCP/IP (4 layers)**: Link, Internet, Transport, Application.
- Memorize the mapping and one responsibility per layer: routing at Network (IP), end-to-end delivery at Transport (TCP/UDP), HTTP/DNS/SMTP at Application.

The mnemonic "Please Do Not Throw Sausage Pizza Away" (Physical, Data Link, Network, Transport, Session, Presentation, Application) is worth having ready. But the interviewer cares more about responsibilities than names.

## TCP vs UDP

- **TCP**: connection-oriented, reliable, ordered, flow and congestion control, full-duplex; header ~20 bytes. Used by HTTP, FTP, SSH, email.
- **UDP**: connectionless, no guarantees, low latency; header 8 bytes. Used by DNS, video calls, gaming, VoIP.
- TCP header highlights: source/dest ports, sequence/ack numbers, flags (SYN, ACK, FIN, RST), window size, checksum.

The interview answer: TCP gives you a "guaranteed, ordered delivery" service at the cost of overhead; UDP gives you "fast and cheap" with no promises. Choose TCP when correctness matters (file transfer), UDP when latency matters and loss is tolerable (live video — a dropped frame is better than a delayed stream).

## TCP three-way handshake (walkthrough)

1. Client -> SYN (sequence number x).
2. Server -> SYN-ACK (ack x+1, own sequence y).
3. Client -> ACK (ack y+1).

Why three steps and not two? Both sides must agree on initial sequence numbers before data flows. With two messages, the server cannot confirm the client received its SYN-ACK. The handshake synchronizes sequence numbers and establishes parameters. Connection teardown uses a four-way handshake (FIN, ACK, FIN, ACK).

## Flow and congestion control

- **Flow control**: prevents receiver overload - TCP's sliding window, advertised by the receiver's window field. The receiver says "I can take 64 KB" and the sender respects it.
- **Congestion control**: prevents network overload - sender-side algorithms: slow start (exponential), congestion avoidance (additive), fast retransmit/recovery on loss; AIMD behavior; variants: Reno, Cubic, BBR.

The one-liner that separates answers: flow control protects the receiver, congestion control protects the network. Slow start doubles the window each round until loss, then halves it — the "additive increase, multiplicative decrease" (AIMD) sawtooth.

## HTTP/HTTPS, DNS

- HTTP request/response model; methods (GET/POST/PUT/PATCH/DELETE), status codes, headers, cookies, caching (ETag, Cache-Control). The status codes and conventions are covered in depth in [API design](../system_design/api_design.md).
- HTTPS = HTTP over TLS: handshake exchanges certificates, negotiates keys (ECDHE), encrypts - prevents eavesdropping/tampering.
- **DNS**: hierarchical resolution - browser cache -> resolver -> root -> TLD -> authoritative. Record types: A, AAAA, CNAME, MX, TXT.

## The "type a URL and press Enter" walkthrough (memorize this)

1. Browser checks its cache for the domain; if absent, asks the OS resolver.
2. DNS resolution walks the hierarchy to find the IP (A record).
3. Browser opens a TCP connection (three-way handshake) to that IP:443.
4. TLS handshake: server presents its certificate, keys are negotiated, the channel is encrypted.
5. Browser sends an HTTP GET request; server responds with HTML (plus headers and cookies).
6. Browser parses HTML, fetches CSS/JS/images (more requests, maybe from a CDN), and renders.

This one question tests DNS + TCP + TLS + HTTP + rendering in a single answer — it is the most common networking interview question, so rehearse it aloud.

## Sockets

- A socket is the endpoint of a connection: IP + port.
- TCP socket flow: server bind/listen/accept; client connect; then read/write.
- WebSockets: full-duplex persistent channel over a single TCP connection after an HTTP upgrade - used by chat and realtime apps. The realtime patterns behind chat are in [high-level design](../system_design/high_level_design.md); the backend implementation in [backend development](../web_development/backend.md).

## Common Interview Questions

- Explain the TCP handshake and why it exists.
- TCP vs UDP - when is UDP the right choice?
- What happens when you type a URL and press Enter? (The classic - DNS, TCP, TLS, HTTP, render)
- How does congestion control work?
- Difference between HTTP and HTTPS.
- What is a socket?

## Common mistakes beginners make

- Confusing flow control with congestion control.
- Not knowing why the handshake is three-way.
- Describing HTTPS as "encrypted HTTP" without mentioning the TLS handshake and certificates.
- Forgetting DNS caching levels when explaining resolution.
- Mixing up OSI and TCP/IP layer counts.

## Quick revision summary

- OSI 7 layers, TCP/IP 4; responsibility per layer matters more than names.
- TCP = reliable ordered (handshake, seq/ack); UDP = fast and lossy.
- Flow control protects the receiver; congestion control protects the network.
- URL walkthrough: DNS -> TCP -> TLS -> HTTP -> render.
- Ports: 80 HTTP, 443 HTTPS, 53 DNS.

## Tips and Edge Cases

- Prepare the "type URL" walkthrough - it is the most common networking interview question.
- Draw the handshake and layer stacks on the whiteboard; diagrams carry half the credit.
- Know at least one real number: default TCP port 80, HTTPS 443, DNS 53.
- Timeouts, retries, and why UDP is chosen for realtime despite loss - be ready with trade-offs.
- Security headers and TLS in practice connect to [authentication and authorization](../web_development/authentication_authorization.md).

## Further Reading

- [OSI Model - Wikipedia](https://en.wikipedia.org/wiki/OSI_model) - Layer responsibilities.
- [HTTP - MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP) - Methods, status codes, caching.
- [Computer Network Tutorials - GeeksforGeeks](https://www.geeksforgeeks.org/computer-network-tutorials/) - Interview-oriented index.
- [An Introduction to Computer Networks](https://intronetworks.cs.luc.edu/) - Free textbook (TCP in depth).

## Related Topics

- [operating_system.md](operating_system.md)
- [backend.md](../web_development/backend.md)
- [basics.md](../cloud_devops/basics.md)
- [authentication_authorization.md](../web_development/authentication_authorization.md)

*Generated by job-prep-cli on 2026-08-05.*
