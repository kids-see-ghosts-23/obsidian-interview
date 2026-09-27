# Operating Systems — Complete Interview Guide

> Covers process management, memory management, CPU scheduling, deadlocks, and threading. Every concept includes diagrams, examples, and common interview questions.

---

## Table of Contents
1. [OS Fundamentals](#1-os-fundamentals)
2. [Process Management](#2-process-management)
3. [Threads](#3-threads)
4. [CPU Scheduling](#4-cpu-scheduling)
5. [Process Synchronization](#5-process-synchronization)
6. [Deadlocks](#6-deadlocks)
7. [Memory Management](#7-memory-management)
8. [Virtual Memory](#8-virtual-memory)
9. [Disk Scheduling](#9-disk-scheduling)
10. [Top 30 Interview Questions & Answers](#10-top-30-interview-questions)

---

## 1. OS Fundamentals

### What is an Operating System?
A system software that acts as an **intermediary** between hardware and user/applications. It manages resources and provides services.

```
┌─────────────────────┐
│   User Applications │  (Chrome, VS Code, etc.)
├─────────────────────┤
│   Operating System  │  (Windows, Linux, macOS)
├─────────────────────┤
│      Hardware       │  (CPU, RAM, Disk, GPU)
└─────────────────────┘
```

### Functions of an OS:
```
1. Process Management    → Create, schedule, terminate processes
2. Memory Management     → Allocate/deallocate RAM
3. File System Management→ Organize data on disks
4. I/O Management       → Control devices (keyboard, mouse, disk)
5. Security & Protection → Control access to resources
6. Networking            → Manage network connections
7. User Interface       → CLI or GUI
```

### Types of OS:
```
Batch OS          → Groups jobs, processes them together (old)
Time-Sharing OS   → Multiple users share CPU time (Unix)
Real-Time OS      → Strict timing requirements (RTOS — used in medical, aerospace)
Distributed OS    → Multiple computers work as one (Google's Borg)
Embedded OS       → Small, specialized (Android, FreeRTOS)
```

### System Calls:
The interface between user programs and the OS kernel.

```
User Program → System Call → Kernel → Hardware

Common system calls:
├── Process: fork(), exec(), wait(), exit()
├── File: open(), read(), write(), close()
├── Memory: malloc(), free(), mmap()
├── Network: socket(), bind(), listen(), connect()
└── Information: getpid(), time(), alarm()
```

### User Mode vs Kernel Mode:
```
User Mode (restricted):
├── Limited access to hardware
├── Can't execute privileged instructions
├── Can't access other process's memory
└── If needs hardware access → system call → switches to kernel mode

Kernel Mode (unrestricted):
├── Full access to hardware
├── Can execute any instruction
├── Can access all memory
└── Runs OS kernel code
```

### Mode Switch:
```
User process runs → Interrupt/Exception/System call → 
Switch to kernel mode → Handle event → 
Switch back to user mode → Resume process
```

---

## 2. Process Management

### What is a Process?
A program in execution. A process is more than just the code — it includes the program counter, registers, variables, heap, stack, and OS resources.

### Process vs Program:
```
Program:   Static code (file on disk) — like a recipe
Process:   Dynamic execution (in memory) — like actually cooking
```

### Process States:
```
         ┌──────────┐
    ┌───→│  New     │ (created)
    │    └────┬─────┘
    │         ↓
    │    ┌──────────┐
    │    │  Ready   │ (waiting for CPU)
    │    └────┬─────┘
    │         ↓
    │    ┌──────────┐     ┌──────────┐
    │    │ Running  │────→│Waiting/  │
    │    └────┬─────┘     │Blocked   │
    │         ↓           └────┬─────┘
    │    ┌──────────┐         │
    │    │Terminated│←────────┘
    │    └──────────┘
    │         ↑
    └─────────┘ (preemption → back to Ready)
```

### Process Control Block (PCB):
Information the OS stores for each process:
```
PCB contains:
├── Process ID (PID)
├── Process State (running, ready, etc.)
├── Program Counter (next instruction address)
├── CPU Registers
├── CPU Scheduling Info (priority, queue position)
├── Memory Management Info (page tables, segment tables)
├── I/O Status Info (open files, devices allocated)
└── Accounting Info (CPU time used, time limits)
```

### Process Creation:
```
Parent Process                    Child Process
     │                                │
     │ fork()                         │
     │ ──────────────────────────────→│ (copy of parent)
     │                                │
     │ exec("new_program")            │
     │ ──────────────────────────────→│ (replaces with new program)
     │                                │
     │ wait()                         │
     │ ←──────────────────────────────│ (child finishes)
```

### Process Termination:
```
Normal: exit() system call
├── Returns exit status to parent
├── OS releases all resources
└── Parent can call wait() to get exit status

Abnormal: signal (SIGKILL, SIGSEGV)
├── Segmentation fault (accessing invalid memory)
├── Division by zero
├── Killed by another process
└── Parent killed (cascading termination)
```

### Orphan vs Zombie Processes:
```
Orphan: Parent dies, child still running
├ → Adopted by init (PID 1)
├ → Continues running normally
└ → Not a problem

Zombie: Child dies, parent hasn't called wait()
├ → Entry still in process table
├ → Uses no resources (just PCB entry)
├ → Problem if too many (process table overflow)
└ → Fix: parent calls wait() or use signal handler
```

### Inter-Process Communication (IPC):
```
1. Pipes (anonymous):
   Parent ←──pipe──→ Child
   One-way communication, related processes only

2. Named Pipes (FIFOs):
   Process A ←──named pipe──→ Process B
   Two-way, unrelated processes

3. Message Queues:
   Process A → [msg1][msg2][msg3] → Process B
   Asynchronous, messages stored in kernel

4. Shared Memory:
   Process A ←──→ [Shared Memory] ←──→ Process B
   Fastest IPC (no kernel copying)
   Requires synchronization (race conditions!)

5. Sockets:
   Process A ←──network──→ Process B
   Can communicate across machines

6. Signals:
   Process A → SIGTERM → Process B
   Async notification (kill, ctrl+c)
```

---

## 3. Threads

### What is a Thread?
A lightweight process — the smallest unit of execution within a process. A process can have multiple threads that share the same memory space.

```
Process with 1 thread:         Process with 3 threads:
┌──────────────────┐          ┌──────────────────┐
│     Process      │          │     Process      │
│ ┌──────────────┐ │          │ ┌──┐ ┌──┐ ┌──┐  │
│ │    Thread 1  │ │          │ │T1│ │T2│ │T3│  │
│ └──────────────┘ │          │ └──┘ └──┘ └──┘  │
│  Code, Data,    │          │  Code, Data,     │
│  Heap (shared)  │          │  Heap (shared)   │
│  Stack (private)│          │  Stack (private) │
└──────────────────┘          └──────────────────┘
```

### Thread vs Process:
| Feature | Thread | Process |
|---------|--------|---------|
| Memory | Shares with other threads in same process | Separate address space |
| Creation | Fast (lightweight) | Slow (heavyweight) |
| Communication | Direct (shared memory) | IPC needed (pipes, sockets) |
| Context Switch | Fast (less state to save) | Slow (more state to save) |
| Crash impact | Can crash entire process | Isolated (other processes unaffected) |
| Examples | UI thread + network thread | Chrome tabs, Docker containers |

### User-Level vs Kernel-Level Threads:
```
User-Level Threads (ULT):
├── Managed by user-space library (not OS)
├── Fast creation and switching
├── If one thread blocks → entire process blocks
└── Examples: Java Green Threads, GNU Pth

Kernel-Level Threads (KLT):
├── Managed by OS kernel
├── Slower creation and switching
├── If one thread blocks → other threads continue
└── Examples: Linux pthreads, Windows threads

Mapping Models:
├── Many-to-One: Many ULT → 1 KLT (simple but no parallelism)
├── One-to-One: 1 ULT → 1 KLT (best, but limited by OS)
├── Many-to-Many: Many ULT → Many KLT (flexible, complex)
└── Two-Level: Combination of above
```

### Thread Safety:
```
Race Condition:
Thread 1: read count (5)
Thread 2: read count (5)
Thread 1: count = 5 + 1 = 6
Thread 2: count = 5 + 1 = 6  ← should be 7!

Solutions:
├── Mutex (Mutual Exclusion) — lock before accessing shared data
├── Semaphore — counting-based synchronization
├── Atomic Operations — hardware-supported indivisible operations
└── Thread-Local Storage — each thread has its own copy
```

### Multithreading Models:
```
Client-Server Model:
├── One thread handles client requests
├── One thread does background processing
└── One thread manages UI

Producer-Consumer Model:
├── Producer thread generates data
├── Consumer thread processes data
└── Shared buffer between them (with synchronization)

Worker Pool Model:
├── Pool of worker threads
├── Tasks placed in a queue
└── Workers pick tasks from queue
```

---

## 4. CPU Scheduling

### What is CPU Scheduling?
Deciding which process/thread gets the CPU next. The OS scheduler runs continuously to maximize CPU utilization, throughput, and responsiveness.

### Key Terms:
```
Burst Time (Execution Time): Time a process needs on CPU
Arrival Time: When a process enters the ready queue
Waiting Time: Time spent waiting in ready queue
Turnaround Time: Total time from arrival to completion
                    = Burst Time + Waiting Time
Response Time: Time from submission to first response
Throughput: Number of processes completed per unit time
```

### Scheduling Algorithms:

#### 1. FCFS (First-Come, First-Served):
```
Processes: P1(24ms), P2(3ms), P3(3ms)

Gantt Chart:
|----P1----|P2|P3|
0          24 27 30

Average Waiting Time = (0 + 24 + 27) / 3 = 17ms
Problem: Convoy effect — short processes wait behind long ones
```

#### 2. SJF (Shortest Job First):
```
Processes: P1(6ms), P2(8ms), P3(7ms), P4(3ms)

Gantt Chart:
|P4|----P1----|--P3--|------P2------|
0  3          9     16             24

Average Waiting Time = (3 + 0 + 9 + 16) / 3 = 9.5ms
(Note: 0 for P1 because it had shortest burst)
Problem: Can't know burst time in advance → use预测
```

#### 3. SRTF (Shortest Remaining Time First):
Preemptive version of SJF. If a new process arrives with shorter remaining time, preempt current process.

#### 4. Round Robin (RR):
Each process gets a fixed time quantum. When time expires, process goes to back of queue.

```
Processes: P1(10ms), P2(4ms), P3(6ms), P4(8ms)
Time Quantum: 4ms

Gantt Chart:
|P1(4)|P2(4)|P3(4)|P4(4)|P1(4)|P3(2)|P4(4)|P1(2)|
0     4     8    12    16    20    22    26    28

Average Waiting Time = (14 + 0 + 10 + 12) / 4 = 9ms
Problem: Context switch overhead if quantum is too small
```

#### 5. Priority Scheduling:
Each process has a priority. CPU goes to highest priority process.

```
Low number = High priority

Processes: P1(10ms, priority=3), P2(4ms, priority=1), P3(6ms, priority=4), P4(8ms, priority=2)

Gantt Chart:
|P2(4)|P4(8)|P1(10)|P3(6)|
0     4    12     22    28

Problem: Starvation — low priority processes never execute
Solution: Aging — gradually increase priority of waiting processes
```

#### 6. Multilevel Queue Scheduling:
```
┌─────────────────┐
│  System Process  │ ← Highest priority
├─────────────────┤
│  Interactive     │
├─────────────────┤
│  Batch          │ ← Lowest priority
└─────────────────┘

Each queue has its own scheduling algorithm.
Inter-queue scheduling: Fixed priority preemptive scheduling
```

#### 7. Multilevel Feedback Queue:
Like multilevel queue, but processes can **move between queues** based on behavior.
- CPU-bound processes → move to lower priority queue
- I/O-bound processes → move to higher priority queue
- Prevents starvation of interactive processes

### Algorithm Comparison:
| Algorithm | Preemptive? | Starvation? | Best For |
|-----------|------------|-------------|----------|
| FCFS | No | No | Simple, batch systems |
| SJF | No | Yes | Minimal average waiting |
| SRTF | Yes | Yes | Minimal average waiting |
| Round Robin | Yes | No | Time-sharing systems |
| Priority | Both | Yes | Real-time systems |

---

## 5. Process Synchronization

### The Problem:
Multiple processes accessing shared data concurrently can lead to **race conditions** — the outcome depends on the order of execution.

### Critical Section:
```
┌──────────────────────────────────┐
│         Critical Section         │
│  (code that accesses shared data)│
└──────────────────────────────────┘

Requirements for solution:
1. Mutual Exclusion — only one process in CS at a time
2. Progress — if no process in CS, a waiting process must enter
3. Bounded Waiting — no process waits forever
```

### Mutex (Mutual Exclusion):
```cpp
// Pseudocode
mutex.lock();
// critical section
shared_data++;
mutex.unlock();
```

### Semaphore:
A variable that controls access to shared resources.

```
Binary Semaphore (0 or 1):
├── Like a mutex
├── wait(S): while(S<=0); S--;
└── signal(S): S++;

Counting Semaphore (0 to N):
├── Allows N concurrent accesses
├── Useful for resource pools (e.g., 5 database connections)
├── wait(S): S--; if S<0, block
└── signal(S): S++; if S<=0, wake blocked process
```

### Classic Synchronization Problems:

#### Producer-Consumer Problem:
```
Producer: generates data → puts in buffer → signals Consumer
Consumer: waits for data → takes from buffer → signals Producer

Shared: Buffer (size N), Mutex, Semaphore(empty=N), Semaphore(full=0)

Producer:
    produce item
    wait(empty)      ← wait if buffer full
    wait(mutex)
    put item in buffer
    signal(mutex)
    signal(full)     ← notify consumer

Consumer:
    wait(full)       ← wait if buffer empty
    wait(mutex)
    take item from buffer
    signal(mutex)
    signal(empty)    ← notify producer
    consume item
```

#### Readers-Writers Problem:
```
Readers: can read simultaneously
Writers: need exclusive access

Solution: Use a mutex for writers, reference count for readers
- First reader acquires lock
- Last reader releases lock
- Writers wait for all readers to finish
```

#### Dining Philosophers Problem:
```
5 philosophers, 5 forks (shared between neighbors)
Each philosopher needs 2 forks to eat

Solution: Asymmetric — odd philosophers pick left first, even pick right first
Or: Limit to 4 philosophers at table
```

### Monitors:
Higher-level synchronization construct. A monitor is a class that:
1. Has shared data
2. Has methods to access that data
3. Only one method can execute at a time (automatic mutual exclusion)

```java
// Java example (synchronized methods act like monitors)
class Buffer {
    private int[] data;
    private int count = 0;
    
    public synchronized void produce(int item) {
        while (count == data.length) wait();  // wait if full
        data[count++] = item;
        notifyAll();  // wake consumers
    }
    
    public synchronized int consume() {
        while (count == 0) wait();  // wait if empty
        int item = data[--count];
        notifyAll();  // wake producers
        return item;
    }
}
```

---

## 6. Deadlocks

### What is a Deadlock?
A situation where two or more processes are **blocked forever**, each waiting for a resource held by another.

```
Process A holds: Resource 1
Process A wants: Resource 2 (held by B)

Process B holds: Resource 2
Process B wants: Resource 1 (held by A)

→ Both wait forever → DEADLOCK
```

### Four Conditions (Coffman Conditions):
All four must hold simultaneously for deadlock to occur:

```
1. Mutual Exclusion     → Resources can't be shared
2. Hold and Wait        → Process holds resource, waits for another
3. No Preemption        → Resources can't be forcibly taken
4. Circular Wait        → Circular chain of processes waiting
```

### Handling Strategies:

#### 1. Deadlock Prevention:
Break one of the four conditions.

```
Break Mutual Exclusion:
→ Make resources sharable (read-only files)
→ Not always possible (printers, write operations)

Break Hold and Wait:
→ Process must request ALL resources at once before starting
→ Wastes resources (may not use all)

Break No Preemption:
→ If process can't get resource, release all held resources
→ Restart later
→ Works for CPU, not for all resources

Break Circular Wait:
→ Order resources numerically
→ Process can only request resources in increasing order
→ No circular chain possible
```

#### 2. Deadlock Avoidance:
Use algorithms to ensure the system never enters an unsafe state.

**Banker's Algorithm:**
```
Before granting a resource request, check if the system
will remain in a SAFE STATE (all processes can eventually finish)

Example:
Available: [3, 3, 2]
P1 needs: [7, 5, 3] → has [0, 1, 0] → needs [7, 4, 3]
P2 needs: [3, 2, 2] → has [2, 0, 0] → needs [1, 2, 2]
P3 needs: [9, 0, 2] → has [3, 0, 2] → needs [6, 0, 0]

Can we find a safe sequence? 
P2 can finish (needs [1,2,2], available [3,3,2]) ✅
→ Available becomes [5, 3, 4]
P1 can finish (needs [7,4,3], available [5,3,4]) ❌
→ Need to check other order...
```

#### 3. Deadlock Detection:
Allow deadlocks, detect them, and recover.

**Resource Allocation Graph (RAG):**
```
Process → Resource: requesting
Resource → Process: allocated

If cycle exists in RAG → deadlock possible
If single instance per resource → deadlock exists
If multiple instances → cycle is necessary but not sufficient
```

**Detection Algorithm:**
```
1. Find a process whose requests can be satisfied with available resources
2. Assume it finishes (releases its resources)
3. Repeat until no more processes can finish
4. If some processes remain → they're deadlocked
```

#### 4. Deadlock Recovery:
```
Method 1: Select a victim
→ Choose a process to kill (minimize cost)
→ Rollback and restart

Method 2: Rollback
→ Roll back to checkpoint
→ Restart from checkpoint

Method 3: Kill all deadlocked processes
→ Nuclear option — guaranteed to break deadlock
→ Very expensive
```

---

## 7. Memory Management

### What is Memory Management?
OS manages allocation and deallocation of RAM. Programs need memory for code, data, stack, and heap.

### Memory Layout of a Process:
```
High Memory
┌──────────────┐
│    Stack     │ ← Local variables, function calls (grows down)
│      ↓       │
│              │
│      ↑       │
│    Heap      │ ← Dynamic memory allocation (grows up)
├──────────────┤
│     BSS      │ ← Uninitialized global/static variables
├──────────────┤
│    Data      │ ← Initialized global/static variables
├──────────────┤
│    Text      │ ← Program code (read-only)
└──────────────┘
Low Memory
```

### Allocation Strategies:

#### Contiguous Allocation:
Each process gets a single contiguous block of memory.

```
Fixed Partitioning:
┌──────┬──────┬──────┬──────┐
│ P1   │ P2   │ P3   │Free  │
│ 4KB  │ 4KB  │ 4KB  │ 4KB  │
└──────┴──────┴──────┴──────┘
Problem: Internal fragmentation (wasted space within partition)

Dynamic Partitioning:
┌──────┬──────┬──────┬───┐
│ P1   │ P2   │ P3   │ F │
│ 3KB  │ 5KB  │ 2KB  │   │
└──────┴──────┴──────┴───┘
Problem: External fragmentation (free space scattered)
```

#### Allocation Algorithms:
```
First Fit:    Allocate first hole that's big enough
              Fast, but can leave small holes at beginning

Best Fit:     Allocate smallest hole that's big enough
              Leaves smallest leftover hole, but slow (search all)

Worst Fit:    Allocate largest hole
              Leaves largest leftover hole, but slow

Next Fit:     Like First Fit, but start searching from last allocation
              Better distribution, but may miss small holes
```

### Paging:
Divide physical memory into fixed-size **frames** and processes into same-size **pages**.

```
Logical Address Space (Process):
┌─────────┐
│  Page 0  │
├─────────┤
│  Page 1  │
├─────────┤
│  Page 2  │
└─────────┘

Physical Memory (RAM):
┌─────────┐
│ Frame 0 │ ← Page 2
├─────────┤
│ Frame 1 │ ← Page 0
├─────────┤
│ Frame 2 │ ← Free
├─────────┤
│ Frame 3 │ ← Page 1
└─────────┘

Page Table: maps Page → Frame
Page 0 → Frame 1
Page 1 → Frame 3
Page 2 → Frame 0
```

**Advantages:**
- No external fragmentation (pages are fixed size)
- Non-contiguous allocation (pages can be anywhere)
- Easy to share memory between processes

**Disadvantage:**
- Internal fragmentation (last page may not be full)
- Page table overhead (extra memory for table)

### Segmentation:
Divide memory into variable-size segments based on logical divisions (code, data, stack).

```
Segment Table:
┌─────────┬────────┬────────┐
│ Segment │ Base   │ Limit  │
├─────────┼────────┼────────┤
│ Code    │ 1400   │ 1000   │
│ Data    │ 6300   │ 400    │
│ Stack   │ 8200   │ 1800   │
└─────────┴────────┴────────┘

Address: (segment_number, offset)
Check: offset < limit? → valid access
       base + offset = physical address
```

### Paging vs Segmentation:
| Feature | Paging | Segmentation |
|---------|--------|-------------|
| Division | Fixed-size pages | Variable-size segments |
| Fragmentation | Internal | External |
| User awareness | Transparent | Visible to programmer |
| Page/Segment table | Page table | Segment table |
| Best for | OS memory management | Logical division of program |

---

## 8. Virtual Memory

### What is Virtual Memory?
A technique that gives each process the illusion of having its own private, contiguous address space, even if physical RAM is insufficient.

```
Process's Virtual Space:        Physical RAM:
┌──────────────┐               ┌──────────────┐
│   Virtual    │               │   Physical   │
│   Page 0     │ ←────────────→│   Frame 3    │
│   Page 1     │ ←────────────→│   Frame 1    │
│   Page 2     │ ←──→ (not in RAM, on disk)
│   Page 3     │ ←──→ (not in RAM, on disk)
└──────────────┘               └──────────────┘
```

### Demand Paging:
Pages are loaded into RAM only when accessed (on demand).

```
1. Process accesses page not in RAM → Page Fault
2. OS traps the page fault
3. OS finds the page on disk (swap space)
4. OS loads the page into a free frame
5. OS updates page table
6. OS restarts the instruction that caused the fault

Page Fault Handling:
┌───────────┐     Page Fault      ┌──────────────┐
│  Process   │ ──────────────────→ │  OS Handler  │
│  (running) │                     └──────┬───────┘
└───────────┘                            │
                                    ┌─────↓──────┐
                                    │Find page on│
                                    │   disk     │
                                    └─────┬──────┘
                                    ┌─────↓──────┐
                                    │Load into   │
                                    │free frame  │
                                    └─────┬──────┘
                                    ┌─────↓──────┐
                                    │Update page │
                                    │  table     │
                                    └─────┬──────┘
                                    ┌─────↓──────┐
                                    │Restart     │
                                    │instruction│
                                    └────────────┘
```

### Page Replacement Algorithms:
When RAM is full and a new page needs to be loaded, which page do we evict?

#### FIFO (First-In, First-Out):
```
Pages: 1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5
Frames: 3

1 → [1, _, _]
2 → [1, 2, _]
3 → [1, 2, 3]
4 → [4, 2, 3] (evict 1 — oldest)
1 → [4, 1, 3] (evict 2 — oldest)
2 → [4, 1, 2] (evict 3 — oldest)
5 → [5, 1, 2] (evict 4 — oldest)
1 → [5, 1, 2] (hit)
2 → [5, 1, 2] (hit)
3 → [5, 3, 2] (evict 1)
4 → [5, 3, 4] (evict 2)
5 → [5, 3, 4] (hit)

Page faults: 9
Problem: Belady's anomaly — more frames can cause MORE page faults!
```

#### LRU (Least Recently Used):
Evict the page that hasn't been used for the longest time.

```
Same example with LRU:

1 → [1, _, _]
2 → [1, 2, _]
3 → [1, 2, 3]
4 → [4, 2, 3] (evict 1 — least recently used)
1 → [4, 2, 1] (evict 3 — least recently used)
2 → [4, 2, 1] (hit)
5 → [5, 2, 1] (evict 4 — least recently used)
1 → [5, 2, 1] (hit)
2 → [5, 2, 1] (hit)
3 → [5, 2, 3] (evict 1 — least recently used)
4 → [5, 4, 3] (evict 2 — least recently used)
5 → [5, 4, 3] (hit)

Page faults: 8
No Belady's anomaly!
```

#### Optimal (OPT / MIN):
Evict the page that won't be used for the longest time in the future.
- **Impossible to implement** (requires future knowledge)
- Used as a benchmark — no algorithm can do better

#### Clock (Second-Chance):
```
Like FIFO, but if a page has been accessed (reference bit = 1),
give it a "second chance" — move to back of queue instead of evicting.

Circular buffer of pages:
┌───┐   ┌───┐   ┌───┐
│ 1 │──→│ 2 │──→│ 3 │──→(back to 1)
└───┘   └───┘   └───┘
  ↑               │
  └───────────────┘

When evicting:
- Check reference bit of current page
- If 1 → set to 0, move to next page (second chance)
- If 0 → evict this page
```

### Thrashing:
When the system spends more time swapping pages than executing processes.

```
Symptoms:
├── Very high page fault rate
├── CPU utilization drops (processes waiting for I/O)
└── System feels extremely slow

Cause: Too many processes competing for too few frames

Solution: Increase RAM, reduce degree of multiprogramming,
          or use working set model to allocate enough frames per process
```

### Working Set Model:
```
Working Set: Set of pages a process has referenced in the last W time units

If process's working set fits in its allocated frames → low page faults
If not → thrashing

OS monitors working set and allocates frames accordingly
```

---

## 9. Disk Scheduling

### Disk Structure:
```
┌────────────────────────────────────┐
│            Disk Platter            │
│  ┌─────────────────────────────┐   │
│  │  Track 0                   │   │
│  │  ┌─────────────────────┐   │   │
│  │  │  Track 1            │   │   │
│  │  │  ┌──────────────┐   │   │   │
│  │  │  │ Track 2      │   │   │   │
│  │  │  └──────────────┘   │   │   │
│  │  └─────────────────────┘   │   │
│  └─────────────────────────────┘   │
└────────────────────────────────────┘
Seek Time: Move head to correct track
Rotational Latency: Wait for sector to rotate under head
Transfer Time: Read/write data
```

### Disk Scheduling Algorithms:

Given: Queue of track requests: 98, 183, 37, 122, 14, 124, 65, 67
Initial head position: 53

#### FCFS:
```
53 → 98 → 183 → 37 → 122 → 14 → 124 → 65 → 67

Total head movement: |53-98| + |98-183| + |183-37| + |37-122| + |122-14| + |14-124| + |124-65| + |65-67|
= 45 + 85 + 146 + 85 + 108 + 110 + 59 + 2 = 640
```

#### SSTF (Shortest Seek Time First):
```
53 → 65 → 67 → 37 → 14 → 98 → 122 → 124 → 183

Total: 12 + 2 + 30 + 23 + 84 + 24 + 2 + 59 = 236
Problem: Starvation of far-away requests
```

#### SCAN (Elevator Algorithm):
```
Head moves in one direction, servicing requests, then reverses.

53 → 37 → 14 → 0 → 14 → 37 → 53 → 65 → 67 → 98 → 122 → 124 → 183

Total: 16 + 23 + 14 + 14 + 23 + 16 + 2 + 2 + 31 + 24 + 2 + 59 = 226
```

#### C-SCAN (Circular SCAN):
```
Like SCAN, but jumps back to beginning instead of reversing.

53 → 65 → 67 → 98 → 122 → 124 → 183 → (jump to 0) → 14 → 37

Total: 12 + 2 + 31 + 24 + 2 + 59 + 183 + 14 + 23 = 350
More uniform wait time than SCAN
```

---

## 10. Top 30 Interview Questions & Answers

**Q1: What is the difference between a process and a thread?**
> A process is a program in execution with its own memory space. A thread is a lightweight unit of execution within a process — threads share the same memory (code, data, heap) but have their own stack and registers. Creating threads is faster, context switching is faster, and communication is easier (shared memory). But a thread crash can kill the entire process.

**Q2: What is a context switch?**
> Saving the state of the currently running process (CPU registers, program counter, etc.) and restoring the state of the next process to run. Overhead: takes time (microseconds), and during this time no useful work is done. More frequent context switches = more overhead.

**Q3: What is the difference between multitasking and multithreading?**
> Multitasking: multiple processes share the CPU (each has its own memory). Multithreading: multiple threads within a single process share memory. Multitasking provides isolation; multithreading provides speed and shared data.

**Q4: Explain FCFS, SJF, and Round Robin scheduling.**
> **FCFS:** processes execute in arrival order. Simple but convoy effect. **SJF:** shortest job first minimizes average waiting time but can't predict burst times and causes starvation. **Round Robin:** each process gets a time quantum, then goes to back of queue. Fair, used in time-sharing systems.

**Q5: What is convoy effect?**
> When short processes are stuck behind one long process in FCFS scheduling. Example: P1(24ms), P2(3ms), P3(3ms). Average wait = (0+24+27)/3 = 17ms. With SJF: (0+3+6)/3 = 3ms. The long process "convoyed" the short ones.

**Q6: What is the difference between deadlock, livelock, and starvation?**
> **Deadlock:** processes blocked forever, each waiting for the other. **Livelock:** processes are running but making no progress (like two people stepping aside for each other). **Starvation:** a process waits indefinitely because higher-priority processes keep getting the resource.

**Q7: What are the four conditions for deadlock?**
> **Mutual exclusion:** resources can't be shared. **Hold and wait:** process holds one resource, waits for another. **No preemption:** resources can't be forcibly taken. **Circular wait:** chain of processes each waiting for the next.

**Q8: What is the difference between paging and segmentation?**
> **Paging:** fixed-size blocks (pages/frames), transparent to user, used by OS. **Segmentation:** variable-size blocks based on logical divisions (code, data, stack), visible to programmer. Paging causes internal fragmentation; segmentation causes external fragmentation.

**Q9: What is a page fault?**
> When a process accesses a page that's not currently in physical RAM. The OS must: (1) detect the fault, (2) find the page on disk, (3) load it into a free frame, (4) update the page table, (5) restart the instruction. This is expensive — each page fault takes milliseconds.

**Q10: What is thrashing and how do you fix it?**
> Thrashing occurs when the system spends more time swapping pages than executing. Cause: too many processes with too few frames. Fix: increase RAM, reduce multiprogramming (fewer processes), or use working set model to allocate enough frames per process.

**Q11: What is virtual memory?**
> A technique that gives each process the illusion of a large, contiguous address space. Pages are loaded on demand from disk. Only active pages need to be in RAM. Allows running programs larger than physical RAM. Achieved through paging + demand loading.

**Q12: What is LRU page replacement?**
> Evict the page that hasn't been used for the longest time. No Belady's anomaly. Implementation: use a stack (recently used on top) or counters. Good balance of performance and implementation complexity.

**Q13: What is the difference between mutex and semaphore?**
> **Mutex:** binary (locked/unlocked), only the thread that acquired it can release it. Used for mutual exclusion. **Semaphore:** can be binary or counting, any thread can signal it. Used for synchronization (producer-consumer). Mutex is like a key; semaphore is like a counter.

**Q14: What is a race condition?**
> When the outcome of a program depends on the timing of concurrent operations. Example: two threads incrementing a shared counter — if both read the value before either writes, one update is lost. Fix: use mutex, atomic operations, or synchronized blocks.

**Q15: What is the difference between user-level and kernel-level threads?**
> **User-level threads:** managed by a library, not the OS. Fast creation/switching, but if one blocks, all block. **Kernel-level threads:** managed by the OS. Slower creation/switching, but one thread blocking doesn't affect others. Most modern OSes use kernel-level threads.

**Q16: What is a system call?**
> The interface between user programs and the OS kernel. When a program needs hardware access or privileged operations, it makes a system call. Examples: `fork()`, `exec()`, `read()`, `write()`. The CPU switches from user mode to kernel mode.

**Q17: What is the difference between user mode and kernel mode?**
> **User mode:** restricted, limited access to hardware and memory. Safe for running applications. **Kernel mode:** unrestricted, full access to hardware and all memory. Used by the OS kernel. Mode switches happen on system calls, interrupts, or exceptions.

**Q18: What is IPC and what are its types?**
> Inter-Process Communication — how processes share data. Types: (1) Pipes (unidirectional, related processes), (2) Named pipes (bidirectional, unrelated processes), (3) Message queues (async, kernel-mediated), (4) Shared memory (fastest, requires synchronization), (5) Sockets (network-capable), (6) Signals (async notifications).

**Q19: What is starvation? How to prevent it?**
> A process waits indefinitely because higher-priority processes always get the resource. Prevention: **aging** — gradually increase the priority of waiting processes. After enough time, even low-priority processes will have high enough priority to execute.

**Q20: What is the banker's algorithm?**
> A deadlock avoidance algorithm. Before granting a resource request, check if the system will remain in a safe state (where all processes can eventually finish). If granting would lead to an unsafe state, the request is delayed.

**Q21: What is Belady's anomaly?**
> With FIFO page replacement, increasing the number of frames can actually increase page faults. This counterintuitive behavior doesn't occur with LRU or Optimal algorithms.

**Q22: What is the difference between internal and external fragmentation?**
> **Internal fragmentation:** wasted space within allocated memory (paging — last page isn't full). **External fragmentation:** free memory exists but is scattered in small non-contiguous blocks (segmentation — can't find a contiguous block large enough).

**Q23: What is a deadlock detection algorithm?**
> Find a process whose resource requests can be satisfied with currently available resources. Assume it finishes and releases its resources. Repeat. Processes that can't finish are deadlocked. Recovery: kill one or more deadlocked processes.

**Q24: What is COPY-ON-WRITE (COW)?**
> When a process forks, instead of copying all pages immediately, both parent and child share the same pages. A page is only copied when one process tries to write to it. Saves memory and time for fork().

**Q25: What is the difference between a mutex and a spinlock?**
> **Mutex:** thread sleeps while waiting (releases CPU). Good for long waits. **Spinlock:** thread busy-waits (keeps checking). Good for very short waits where sleep/wake overhead is higher than spinning.

**Q26: What is a semaphore? Explain binary and counting semaphores.**
> A synchronization primitive — an integer variable accessed via wait() and signal(). **Binary semaphore (0/1):** like a mutex, allows one process at a time. **Counting semaphore (0 to N):** allows up to N concurrent accesses (e.g., 5 database connections).

**Q27: What is the dining philosophers problem?**
> 5 philosophers sit at a table with 5 forks. Each needs 2 forks to eat. If each philosopher picks up their left fork, no one can eat → deadlock. Solutions: odd philosophers pick left first, limit to 4 philosophers, or use a coordinator.

**Q28: What is memory-mapped I/O?**
> Device registers and memory are mapped to the same address space. The CPU uses regular load/store instructions to communicate with devices (instead of special I/O instructions). Simplifies programming and allows direct memory access (DMA).

**Q29: What is a TLB (Translation Lookaside Buffer)?**
> A cache for page table entries. When a virtual address needs to be translated to physical address, the TLB is checked first. If the entry is there (TLB hit), translation is fast. If not (TLB miss), the page table must be consulted. TLB has very high hit rate (>99%) due to spatial/temporal locality.

**Q30: What happens when you type a command in the terminal?**
> (1) Shell reads the command. (2) Shell parses it (identifies program, arguments). (3) Shell forks a child process. (4) Child calls exec() to load the program. (5) OS loads program into memory, sets up page tables. (6) CPU starts executing the program's code. (7) Parent (shell) waits for child to finish. (8) When child exits, shell displays the next prompt.

---

*This covers ~95% of OS questions asked in interviews. Focus on processes, threads, scheduling, deadlocks, and virtual memory — these are the most commonly asked.*
