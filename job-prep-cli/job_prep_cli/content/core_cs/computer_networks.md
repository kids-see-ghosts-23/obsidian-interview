# Computer Networks

Networking questions - TCP handshakes, HTTP, DNS, sockets - appear in 15-20 LPA interviews at product companies and in backend roles. Interviewers test understanding of what actually happens when a browser loads a page.

## OSI vs TCP/IP

- **OSI (7 layers)**: Physical, Data Link, Network, Transport, Session, Presentation, Application.
- **TCP/IP (4 layers)**: Link, Internet, Transport, Application.
- Memorize the mapping and one responsibility per layer: routing at Network (IP), end-to-end delivery at Transport (TCP/UDP), HTTP/DNS/SMTP at Application.

## TCP vs UDP

- **TCP**: connection-oriented, reliable, ordered, flow and congestion control, full-duplex; header ~20 bytes. Used by HTTP, FTP, SSH, email.
- **UDP**: connectionless, no guarantees, low latency; header 8 bytes. Used by DNS, video calls, gaming, VoIP.
- TCP header highlights: source/dest ports, sequence/ack numbers, flags (SYN, ACK, FIN, RST), window size, checksum.

## TCP three-way handshake

1. Client -> SYN (sequence number x).
2. Server -> SYN-ACK (ack x+1, own sequence y).
3. Client -> ACK (ack y+1).

Connection teardown uses a four-way handshake (FIN, ACK, FIN, ACK). State the purpose: synchronize sequence numbers and establish parameters before data flows.

## Flow and congestion control

- **Flow control**: prevents receiver overload - TCP's sliding window, advertised by the receiver's window field.
- **Congestion control**: prevents network overload - sender-side algorithms: slow start (exponential), congestion avoidance (additive), fast retransmit/recovery on loss; AIMD behavior; variants: Reno, Cubic, BBR.

## HTTP/HTTPS, DNS

- HTTP request/response model; methods (GET/POST/PUT/PATCH/DELETE), status codes, headers, cookies, caching (ETag, Cache-Control).
- HTTPS = HTTP over TLS: handshake exchanges certificates, negotiates keys (ECDHE), encrypts - prevents eavesdropping/tampering.
- **DNS**: hierarchical resolution - browser cache -> resolver -> root -> TLD -> authoritative. Record types: A, AAAA, CNAME, MX, TXT.

## Sockets

- A socket is the endpoint of a connection: IP + port.
- TCP socket flow: server bind/listen/accept; client connect; then read/write.
- WebSockets: full-duplex persistent channel over a single TCP connection after an HTTP upgrade - used by chat and realtime apps.

## Common interview questions

- Explain the TCP handshake and why it exists.
- TCP vs UDP - when is UDP the right choice?
- What happens when you type a URL and press Enter? (The classic - DNS, TCP, TLS, HTTP, render)
- How does congestion control work?
- Difference between HTTP and HTTPS.
- What is a socket?

## Tips and edge cases

- Prepare the "type URL" walkthrough - it is the most common networking interview question.
- Draw the handshake and layer stacks on the whiteboard; diagrams carry half the credit.
- Know at least one real number: default TCP port 80, HTTPS 443, DNS 53.
- Timeouts, retries, and why UDP is chosen for realtime despite loss - be ready with trade-offs.

## Further Reading

- [OSI Model - Wikipedia](https://en.wikipedia.org/wiki/OSI_model) - Layer responsibilities.
- [HTTP - MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP) - Methods, status codes, caching.
- [Computer Network Tutorials - GeeksforGeeks](https://www.geeksforgeeks.org/computer-network-tutorials/) - Interview-oriented index.
- [An Introduction to Computer Networks](https://intronetworks.cs.luc.edu/) - Free textbook (TCP in depth).
