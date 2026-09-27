# System Design — Complete Interview Guide

> Covers the fundamentals of system design and walks through 5 complete system design problems you'll be asked in interviews. Focus on entry-level to mid-level design questions.

---

## Table of Contents
1. [System Design Fundamentals](#1-system-design-fundamentals)
2. [Building Blocks](#2-building-blocks)
3. [Design a URL Shortener](#3-design-a-url-shortener-bitly)
4. [Design a Chat Application](#4-design-a-chat-application-whatsapp)
5. [Design a Rate Limiter](#5-design-a-rate-limiter)
6. [Design a Notification System](#6-design-a-notification-system)
7. [Design a Parking Lot System](#7-design-a-parking-lot-system)
8. [Interview Tips](#8-interview-tips)

---

## 1. System Design Fundamentals

### What is System Design?
Designing a system to handle **millions of users**, **terabytes of data**, and **high availability** while keeping things simple and maintainable.

### Key Metrics to Know:
```
Latency:        Time for one request to get a response
Throughput:     Requests per second the system handles
Availability:   % of time the system is up (99.9% = 8.76 hrs downtime/year)
Scalability:    System's ability to handle growing load
Consistency:    Every read gets the most recent write
Durability:     Data survives crashes
```

### Availability Tiers:
```
99%    → 3.65 days downtime/year
99.9%  → 8.76 hours/year (3 nines)
99.99% → 52.6 minutes/year (four nines)
99.999%→ 5.26 minutes/year (five nines)
```

### The CAP Theorem:
In a distributed system, you can only guarantee 2 of 3:

```
C — Consistency: Every read gets the latest write
A — Availability: Every request gets a response (not error)
P — Partition Tolerance: System works despite network failures

Since network partitions WILL happen, you must choose:
├── CP: Consistent + Partition-tolerant (may be unavailable)
│   Example: MongoDB (default), HBase, Redis Cluster
└── AP: Available + Partition-tolerant (may be inconsistent)
    Example: Cassandra, DynamoDB, CouchDB
```

### PACELC Theorem (Extension of CAP):
```
In case of Partition:
    Choose Availability (PA) or Consistency (PC)
Else (normal operation):
    Choose Latency (EL) or Consistency (EC)

Examples:
DynamoDB: PA/EL (available + fast)
MongoDB:  PC/EC (consistent + consistent)
```

---

## 2. Building Blocks

### Load Balancer:
```
Purpose: Distribute traffic across multiple servers

Algorithms:
├── Round Robin          → Requests go to servers in order (1→2→3→1...)
├── Least Connections    → Send to server with fewest active connections
├── IP Hash              → Same client IP → same server (session persistence)
├── Random               → Random server selection
└── Weighted Round Robin → More powerful servers get more traffic

Types:
├── Layer 4 (Transport)  → Routes based on IP + port (faster, less flexible)
├── Layer 7 (Application)→ Routes based on HTTP headers, URL (more flexible)
└── DNS Load Balancing   → DNS returns different IPs (simplest)

Examples: Nginx, HAProxy, AWS ALB/NLB, Cloudflare
```

### Caching:
```
Purpose: Store frequently accessed data in fast storage (RAM)

Where to cache:
├── Browser Cache       → HTTP headers control this
├── CDN Cache           → Content near users (images, videos, static files)
├── Application Cache   → Redis/Memcached in front of database
├── Database Cache      → Query cache, materialized views
└── CPU Cache           → L1/L2/L3 (hardware level)

Cache-Aside Pattern (most common):
1. App checks cache first
2. Cache HIT → return cached data
3. Cache MISS → query database → store in cache → return

Cache Invalidation Strategies:
├── TTL (Time-To-Live)  → Expire after N seconds
├── Write-Through       → Write to cache + database simultaneously
├── Write-Behind        → Write to cache, async write to database
├── Event-Driven        → Invalidate when data changes
└── LRU (Least Recently Used) → Evict oldest accessed item

Eviction Policies:
├── LRU  → Evict least recently used (most common)
├── LFU  → Evict least frequently used
├── FIFO → Evict oldest
└── Random → Random eviction
```

### Database Scaling:
```
Vertical Scaling (Scale Up):
├── Bigger server (more CPU, RAM, disk)
├── Simple but limited
└── No code changes needed

Horizontal Scaling (Scale Out):
├── More servers
├── Complex but nearly unlimited
└── Requires application changes

Database Replication:
├── Primary-Replica: One writes, many read (read scaling)
├── Multi-Primary: Multiple can write (complex sync)
└── Synchronous vs Asynchronous replication

Sharding (Horizontal Partitioning):
├── Split data across multiple databases by shard key
├── Example: Users 1-1M on DB1, 1M-2M on DB2
├── Challenge: Cross-shard queries, rebalancing
└── Techniques: Range-based, hash-based, directory-based
```

### Message Queue:
```
Purpose: Decouple producers and consumers, handle async processing

How it works:
Producer → [Queue] → Consumer

Types:
├── Point-to-Point (one consumer per message)
├── Pub/Sub (multiple consumers per message)
└── Streaming (Kafka — replayable, ordered)

Benefits:
├── Asynchronous processing (don't block the user)
├── Load leveling (smooth out traffic spikes)
├── Fault tolerance (messages survive consumer crashes)
└── Decoupling (producer doesn't know about consumer)

Examples: RabbitMQ, Apache Kafka, AWS SQS, Redis Pub/Sub
```

### Content Delivery Network (CDN):
```
Purpose: Serve static content from edge servers near users

How it works:
1. User requests image.example.com/image.jpg
2. DNS resolves to nearest CDN edge server
3. Edge server checks cache
4. Cache HIT → serve from edge (fast!)
5. Cache MISS → fetch from origin server → cache → serve

Use for: Static assets (images, CSS, JS, videos)
Don't use for: Dynamic content (personalized pages, API responses)

Types:
├── Push CDN: Origin pushes content to edges (proactive)
└── Pull CDN: Edges pull from origin on first request (reactive)

Examples: Cloudflare, AWS CloudFront, Akamai, Fastly
```

### API Design:
```
REST (most common):
├── Resources identified by URLs
├── HTTP methods: GET, POST, PUT, DELETE
├── Stateless
└── JSON format

GraphQL:
├── Client specifies exactly what data it needs
├── Single endpoint
├── No over-fetching or under-fetching
└── Good for complex, nested data

gRPC:
├── Binary protocol (fast)
├── Protocol Buffers (protobuf)
├── Bidirectional streaming
└── Good for microservices

Rate Limiting:
├── Token Bucket: Tokens refill at fixed rate, each request takes one
├── Sliding Window: Count requests in time window
├── Fixed Window: Count per fixed period (e.g., 100/min)
└── Leaky Bucket: Process requests at fixed rate
```

### Consistent Hashing:
```
Problem: Regular hashing (key % N) causes massive redistribution when N changes

Solution: Map both servers and keys to a ring (0 to 2^32)

    Server A (0)
         ╱    ╲
   Key 3         Key 1
       ╱           ╲
Server D           Server B
       ╲           ╱
   Key 2         Key 4
         ╲    ╱
    Server C (2^32)

Keys are assigned to the nearest server clockwise.
When a server is added/removed, only nearby keys are affected.
```

---

## 3. Design a URL Shortener (Bit.ly)

### Requirements:
```
Functional:
├── Given a long URL → generate short URL
├── Given a short URL → redirect to original URL
├── Custom aliases (optional)
└── Expiration (optional)

Non-Functional:
├── High availability (redirects must work)
├── Low latency (< 100ms)
├── 100M URLs created, 10:1 read:write ratio
└── Not guessable short URLs
```

### Estimation:
```
Write: 100M URLs / year ≈ 3 QPS
Read: 10:1 ratio → 30 QPS
Storage: 100M URLs × 500 bytes ≈ 50GB (fits on one server)
Bandwidth: 30 reads/sec × 500 bytes ≈ 15 KB/s (tiny)
```

### Database Schema:
```sql
CREATE TABLE urls (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    short_code VARCHAR(10) UNIQUE NOT NULL,
    long_url TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    expires_at TIMESTAMP,
    user_id BIGINT,
    click_count BIGINT DEFAULT 0
);

CREATE INDEX idx_short_code ON urls(short_code);
```

### Short Code Generation:
```
Option 1: Hash + truncate
├── MD5(long_url) → first 7 characters
├── Problem: collisions
└── Solution: append counter, retry

Option 2: Base62 encoding
├── Convert auto-increment ID to base62 (a-z, A-Z, 0-9)
├── ID 1 → "b", ID 12345 → "dnh"
├── 6 chars → 62^6 ≈ 56 billion unique URLs
├── No collisions (deterministic)
└── ✅ Best approach

Option 3: Pre-generated key service
├── Generate millions of unique keys ahead of time
├── Keys stored in a separate database
├── Fast but requires extra infrastructure
```

### Architecture:
```
Client (Browser)
    ↓
Load Balancer (Nginx)
    ↓
URL Shortener Service (API)
    ├── POST /shorten { long_url: "..." } → { short_url: "abc123" }
    └── GET /{ short_code } → 301 Redirect to long_url
    ↓
Database (MySQL/PostgreSQL)
    ↓
Cache (Redis) — for hot URLs
```

### Redirect Flow:
```
1. User visits bit.ly/abc123
2. Load balancer routes to URL shortener service
3. Service checks Redis cache for "abc123"
4. Cache HIT → return long_url → 301 redirect
5. Cache MISS → query database → store in cache → 301 redirect
6. Browser follows redirect to original URL
```

### 301 vs 302 Redirect:
```
301 Moved Permanently:
├── Browser caches the redirect
├── Subsequent visits go directly to long URL
├── Reduces load on shortener service
└── Use when URL will never change

302 Found (Temporary):
├── Browser always hits shortener service first
├── Useful for analytics (count clicks)
├── Can change destination later
└── Use when you need to track/metric clicks
```

### Key Design Decisions:
```
1. Hash vs Base62: Base62 (no collisions, deterministic)
2. Cache hot URLs in Redis (90%+ will be cached)
3. Use 301 for performance, 302 for analytics
4. Database: Single MySQL with read replicas (write is rare)
5. Rate limiting: Prevent abuse (100 URLs/minute per user)
```

---

## 4. Design a Chat Application (WhatsApp)

### Requirements:
```
Functional:
├── 1-on-1 messaging
├── Group messaging
├── Online/offline status
├── Message delivery status (sent, delivered, read)
├── Message history
└── Media sharing (images, videos)

Non-Functional:
├── Real-time (low latency)
├── High availability
├── Message ordering
├── Offline support (queue messages)
└── End-to-end encryption (optional)
```

### Estimation:
```
Users: 50M daily active users
Messages: 40 messages/user/day = 2B messages/day
Storage: 2B messages × 100 bytes = 200GB/day
Bandwidth: 2B messages × 100 bytes / 86400 sec ≈ 2.3 MB/s (tiny)
```

### Protocol Choice: WebSocket
```
HTTP: Client → Server (request-response, not real-time)
WebSocket: Client ↔ Server (bidirectional, persistent connection)

WebSocket Handshake:
1. Client sends HTTP upgrade request
2. Server responds with 101 Switching Protocols
3. Connection upgraded to WebSocket (persistent)
4. Both sides can send messages anytime
```

### Architecture:
```
Client (Mobile/Web)
    ↓ WebSocket connection
Chat Server (Node.js/Go)
    ├── WebSocket handler
    ├── Message routing
    ├── Presence tracking
    └── Message queue integration
    ↓
Message Queue (Kafka)
    ├── Buffers messages for offline users
    ├── Ensures message ordering
    └── Handles delivery to multiple devices
    ↓
Database (MongoDB/PostgreSQL)
    ├── Messages collection
    ├── Users collection
    └── Conversations collection
```

### Database Schema:
```sql
-- Users
CREATE TABLE users (
    user_id BIGINT PRIMARY KEY,
    name VARCHAR(100),
    phone VARCHAR(20) UNIQUE,
    status VARCHAR(20), -- online, offline, last_seen
    created_at TIMESTAMP
);

-- Conversations (1-on-1 or group)
CREATE TABLE conversations (
    conversation_id BIGINT PRIMARY KEY,
    type ENUM('direct', 'group'),
    created_at TIMESTAMP
);

-- Conversation members
CREATE TABLE conversation_members (
    conversation_id BIGINT,
    user_id BIGINT,
    role ENUM('member', 'admin'),
    joined_at TIMESTAMP
);

-- Messages
CREATE TABLE messages (
    message_id BIGINT PRIMARY KEY,
    conversation_id BIGINT,
    sender_id BIGINT,
    content TEXT,
    media_url TEXT,
    created_at TIMESTAMP,
    status ENUM('sent', 'delivered', 'read')
);
```

### Message Flow:
```
1. Alice sends message to Bob
2. Alice's client → WebSocket → Chat Server
3. Chat Server:
   a. Store message in database
   b. Check if Bob is online
4. If Bob is online:
   Chat Server → WebSocket → Bob's client (real-time)
5. If Bob is offline:
   Chat Server → Kafka → queue message
   When Bob comes online → deliver queued messages
6. Bob's client ACK received → update status to "delivered"
7. Bob reads → update status to "read"
```

### Message Ordering:
```
Problem: Messages from different servers may arrive out of order

Solution: Timestamp + sequence number
├── Each message gets a timestamp
├── Within a conversation, order by timestamp
├── Use monotonic clocks or logical clocks (Lamport timestamps)
└── Display order: timestamp ascending
```

### Presence (Online/Offline Status):
```
Approach 1: Heartbeat
├── Client sends heartbeat every 30 seconds
├── Server marks user offline if no heartbeat for 60 seconds
└── Simple but has delay

Approach 2: Redis presence set
├── On connect: add user_id to Redis set with TTL
├── Periodic refresh: extend TTL
├── On disconnect: remove from Redis
└── Check: SISMEMBER presence:user_id
```

---

## 5. Design a Rate Limiter

### Requirements:
```
├── Limit requests per client/IP
├── Different limits for different endpoints
├── Return 429 Too Many Requests when exceeded
├── Low latency (check must be fast)
└── Distributed (works across multiple servers)
```

### Algorithms:

#### Token Bucket:
```
Bucket has N tokens, refills at R tokens/second

Each request consumes 1 token
If bucket empty → reject

Example: 10 tokens, 1 refills/sec
├── Request 1: bucket has 10 → allow (9 left)
├── Request 2: bucket has 9 → allow (8 left)
├── ... 10 requests → bucket empty
├── Request 11: bucket empty → reject (429)
└── After 1 second: bucket has 1 token → allow next request

✅ Used by: Amazon, Stripe
```

#### Sliding Window Log:
```
Store timestamp of each request in sorted set

When new request arrives:
1. Remove all requests older than window
2. Count remaining requests
3. If count < limit → allow, add to log
4. If count >= limit → reject

Example: 100 requests/minute
├── Check: how many requests in last 60 seconds?
├── If < 100 → allow
└── If >= 100 → reject

✅ Accurate but memory-heavy (stores every timestamp)
```

#### Fixed Window Counter:
```
Divide time into fixed windows (e.g., 1-minute intervals)

Each window has a counter
├── Window 1 (00:00-00:59): count = 45
├── Window 2 (01:00-01:59): count = 102 → reject!

Problem: Burst at window boundary
├── 00:59: 100 requests (max)
├── 01:00: 100 requests (max)
└── In 1 second (00:59:59 to 01:00:00): 200 requests!
```

#### Sliding Window Counter (Best Balance):
```
Combines fixed window with weighted average

Current window count + (previous window count × overlap percentage)

Example: 100 req/min, current window: 25, previous window: 80
Overlap: 30 seconds = 50% of previous window
Effective count = 25 + (80 × 0.5) = 65 < 100 → allow
```

### Architecture:
```
Client → API Gateway / Load Balancer
              ↓
        Rate Limiter (middleware)
              ↓
        Check Redis: GET rate:{client_id}:{window}
              ↓
        If count < limit → INCR + allow
        If count >= limit → reject (429)
              ↓
        Forward to backend service
```

### Redis Implementation (Token Bucket):
```
# Lua script for atomicity
local key = KEYS[1]
local limit = tonumber(ARGV[1])
local refill_rate = tonumber(ARGV[2])
local now = tonumber(ARGV[3])

local bucket = redis.call('HMGET', key, 'tokens', 'last_refill')
local tokens = tonumber(bucket[1]) or limit
local last_refill = tonumber(bucket[2]) or now

-- Refill tokens
local elapsed = now - last_refill
tokens = math.min(limit, tokens + elapsed * refill_rate)

-- Check
if tokens >= 1 then
    tokens = tokens - 1
    redis.call('HMSET', key, 'tokens', tokens, 'last_refill', now)
    redis.call('EXPIRE', key, 60)
    return 1  -- allowed
else
    return 0  -- rejected
end
```

---

## 6. Design a Notification System

### Requirements:
```
├── Send push notifications (mobile)
├── Send email notifications
├── Send SMS notifications
├── Different notification types (marketing, transactional)
├── User preferences (opt-in/out)
└── Scheduling (send at specific time)
```

### Architecture:
```
API Service → Validation, routing
    ↓
Notification Service → Decides which channel(s) to use
    ↓
┌─────────┬──────────┬────────┐
│  Push   │  Email   │  SMS   │
│  (FCM)  │ (SES)    │(Twilio)│
└─────────┴──────────┴────────┘
    ↓
Message Queue (Kafka) → Decouples sending from processing
    ↓
Analytics Service → Track delivery, open rates, clicks
```

### Key Design Decisions:
```
1. Async Processing: Queue notifications, don't block the user
2. Retry Logic: If send fails, retry with exponential backoff
3. Rate Limiting: Don't spam users (max 5 push/hour)
4. Preferences: Store user notification settings
5. Deduplication: Don't send same notification twice
6. Template System: Reusable notification templates
```

---

## 7. Design a Parking Lot System

### Requirements:
```
Functional:
├── Park vehicle (assign spot)
├── Remove vehicle (find spot, calculate fee)
├── Multiple vehicle types (car, truck, motorcycle)
├── Multiple floors
├── Display available spots
└── Payment processing

Non-Functional:
├── Real-time availability updates
├── Handle high throughput (entry/exit)
└── Concurrent access
```

### Object-Oriented Design:
```java
// Vehicle types
enum VehicleType { CAR, TRUCK, MOTORCYCLE }

// Vehicle
class Vehicle {
    String licensePlate;
    VehicleType type;
}

// Parking Spot
class ParkingSpot {
    int spotNumber;
    VehicleType spotType;  // COMPACT, REGULAR, LARGE
    Vehicle vehicle;       // null if empty
    boolean isAvailable();
}

// Parking Floor
class ParkingFloor {
    int floorNumber;
    List<ParkingSpot> spots;
    int getAvailableSpots(VehicleType type);
}

// Parking Lot (Singleton)
class ParkingLot {
    static ParkingLot instance;
    List<ParkingFloor> floors;
    Map<String, ParkingSpot> vehicleToSpot;  // licensePlate → spot
    
    ParkingSpot parkVehicle(Vehicle vehicle);
    double removeVehicle(String licensePlate);
}

// Entry/Exit Panel
class EntryPanel {
    ParkingSpot assignSpot(Vehicle vehicle);
    Ticket issueTicket(Vehicle vehicle);
}

class ExitPanel {
    double calculateFee(Ticket ticket);
    void processPayment(Ticket ticket, PaymentMethod method);
}

// Ticket
class Ticket {
    String ticketId;
    Vehicle vehicle;
    ParkingSpot spot;
    LocalDateTime entryTime;
}
```

### Fee Calculation Strategy:
```java
interface FeeStrategy {
    double calculateFee(LocalDateTime entry, LocalDateTime exit, VehicleType type);
}

class HourlyFeeStrategy implements FeeStrategy {
    // Car: $2/hour, Truck: $4/hour, Motorcycle: $1/hour
}

class FlatRateStrategy implements FeeStrategy {
    // Fixed fee regardless of duration
}
```

### Database Schema:
```sql
CREATE TABLE parking_spots (
    id INT PRIMARY KEY,
    floor_id INT,
    spot_number INT,
    spot_type ENUM('COMPACT', 'REGULAR', 'LARGE'),
    is_available BOOLEAN DEFAULT TRUE
);

CREATE TABLE vehicles (
    license_plate VARCHAR(20) PRIMARY KEY,
    vehicle_type ENUM('CAR', 'TRUCK', 'MOTORCYCLE')
);

CREATE TABLE tickets (
    ticket_id VARCHAR(36) PRIMARY KEY,
    vehicle_plate VARCHAR(20),
    spot_id INT,
    entry_time TIMESTAMP,
    exit_time TIMESTAMP,
    fee DECIMAL(10,2)
);
```

---

## 8. Interview Tips

### How to Approach System Design Questions:

```
Step 1: Clarify Requirements (5 min)
├── What features are in scope?
├── What's the scale? (users, data, QPS)
├── What are the constraints? (latency, consistency)
└── Any specific tech preferences?

Step 2: Estimate Scale (5 min)
├── How many users? DAU? MAU?
├── Read:Write ratio?
├── Data size per record?
├── Total storage needed?
└── QPS estimates

Step 3: High-Level Design (10 min)
├── Draw the main components
├── Show data flow
├── Identify key services
└── Choose database type

Step 4: Deep Dive (15 min)
├── Design specific components
├── Address bottlenecks
├── Add caching, queues, load balancers
└── Handle edge cases

Step 5: Wrap Up (5 min)
├── Summarize the design
├── Discuss trade-offs
├── Mention what you'd do differently at scale
└── Talk about monitoring and deployment
```

### Common Mistakes:
```
❌ Jumping into implementation immediately
❌ Not asking clarifying questions
❌ Choosing wrong database (SQL vs NoSQL)
❌ Ignoring scalability from the start
❌ Not discussing trade-offs
❌ Over-engineering (premature optimization)
❌ Forgetting about monitoring, logging, deployment
```

### Good Trade-offs to Mention:
```
SQL vs NoSQL:
├── SQL: better for complex queries, relationships, ACID
└── NoSQL: better for scale, flexibility, high write throughput

Caching:
├── Pro: faster reads, reduced database load
└── Con: cache invalidation complexity, stale data risk

Synchronous vs Asynchronous:
├── Sync: simpler, immediate response
└── Async: better scalability, fault tolerance, but eventual consistency

Vertical vs Horizontal Scaling:
├── Vertical: simpler, no code changes, but limited
└── Horizontal: unlimited, but complex (data consistency, distribution)
```

### Resource Estimation Cheat Sheet:
```
1 million users:
├── Storage: ~100GB (depends on data type)
├── Bandwidth: ~100 Mbps
├── QPS: ~100-1000 (depends on app)

1 billion users:
├── Storage: ~100TB
├── Bandwidth: ~100 Gbps
├── QPS: ~100K-1M

Typical web app:
├── Read-heavy: 90% reads, 10% writes
├── Average response: 100-500ms
├── Database queries: 10-50ms
└── Cache lookups: 1-5ms
```

### Key Technologies to Know:
```
Load Balancers: Nginx, HAProxy, AWS ALB/NLB
Caching: Redis, Memcached, Varnish
Databases: MySQL, PostgreSQL, MongoDB, Cassandra, Redis
Message Queues: Kafka, RabbitMQ, AWS SQS, Redis Pub/Sub
Search: Elasticsearch, Solr
CDN: Cloudflare, AWS CloudFront
Monitoring: Prometheus, Grafana, Datadog, ELK Stack
```

---

*System design interviews are about trade-offs, not finding the "perfect" solution. Explain your reasoning, discuss alternatives, and show you can think about scale. Practice explaining designs out loud — that's more valuable than memorizing solutions.*
