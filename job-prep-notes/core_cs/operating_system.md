# Operating Systems

## Table of Contents

- [Processes vs threads](#processes-vs-threads)
- [Scheduling algorithms](#scheduling-algorithms)
- [Synchronization](#synchronization)
- [Deadlock](#deadlock)
- [Memory management](#memory-management)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


OS questions are a guaranteed section of 15-20 LPA interviews at Amazon, Google and Flipkart. Focus on processes/threads, synchronization, deadlock, and memory management - the topics interviewers actually ask. Think of the OS as the building's manager: it allocates rooms (memory), schedules who uses the elevator (CPU), and makes sure no two people collide in a corridor (synchronization).

## Processes vs threads

- **Process**: an isolated execution unit with its own address space, file descriptors and PCB (process control block). Context switch is expensive (kernel mode, TLB/cache flush).
- **Thread**: a lightweight unit inside a process; threads share the process's address space and resources, each has its own stack and registers. Context switch is cheap.
- Process communication: pipes, shared memory, message queues, sockets. Threads communicate through shared memory (with synchronization!).
- Models: many-to-one, one-to-one, many-to-many user/kernel thread mapping.

The one-sentence answer to "process vs thread": processes are isolated (crash-safe, expensive to create) and threads share memory (fast, but a bug in one thread can corrupt the whole process). Web servers use thread/process pools — the same idea appears in [system design](../system_design/scalability.md) when you discuss handling 10k connections.

## Scheduling algorithms

- **FCFS**: first come first served - convoy effect (a long job makes everyone wait).
- **SJF / SRTF**: shortest job first - optimal average waiting time but needs future knowledge.
- **Round Robin**: fixed time quantum, fair, great responsiveness - most real systems use variants.
- **Priority scheduling**: starvation risk -> aging (gradually raise priority of waiting processes).
- **MLFQ**: multiple queues with priorities and time slices - used in real OSes.

Compare by metrics: throughput, turnaround, waiting, and response time. Say "Round Robin for responsiveness, SJF for minimal waiting, MLFQ for the real-world mix" — that one line covers the topic.

## Synchronization

- **Critical section**: code touching shared data; must be mutually exclusive.
- **Mutex**: mutual exclusion lock - one owner; if locked, block (or spin).
- **Semaphore**: counter-based; counting (n resources) vs binary (0/1, like a mutex). Semaphores have no owner and can signal from another thread.
- **Monitor**: high-level construct with condition variables (Java `synchronized` + `wait/notify`).
- Classic problems: producer-consumer (bounded buffer), reader-writer, dining philosophers.
- **Atomic operations / lock-free**: CAS (compare-and-swap) - the basis of lock-free data structures.

```python
import threading

lock = threading.Lock()
count = 0

def increment():
    global count
    with lock:            # critical section
        count += 1
```

The mutex-vs-semaphore question is a favourite: a mutex is a binary lock with ownership (only the locker can unlock); a semaphore is a counter (a thread can signal another thread's semaphore). Classic example: the producer-consumer problem uses two semaphores (empty slots, filled slots) to coordinate a bounded buffer.

## Deadlock

Four necessary conditions (all must hold): **mutual exclusion, hold and wait, no preemption, circular wait**.

- **Prevention**: break one condition (e.g., acquire locks in a fixed global order to break circular wait).
- **Avoidance**: Banker's algorithm - refuse allocations that could lead to deadlock.
- **Detection/recovery**: wait-for graph cycles; kill or rollback processes.

Real example for interviews: two threads each holding one lock and waiting for the other — thread A locks X then wants Y; thread B locks Y then wants X. Fix: both acquire in the same order (X then Y). This pattern (ordering resources to prevent circular wait) is the same instinct behind avoiding [race conditions in databases](../databases_sql/transactions_isolation.md).

## Memory management

- **Paging**: fixed-size pages mapped via page tables; virtual to physical translation; TLB caches translations.
- **Virtual memory**: address space larger than RAM; pages swapped to disk - enables overcommit and isolation.
- **Page replacement**: FIFO, LRU, Optimal (Belady's anomaly: FIFO can page fault more with more frames).
- **Segmentation**: variable-size segments; fragmented.
- **Thrashing**: too much swapping, throughput collapses.

The mental model: virtual memory is a translator. Programs believe they have a huge private address space; the OS's page table maps each virtual page to a physical frame (or disk). The TLB is the small fast cache of recent translations. LRU page replacement is the same LRU you use in [cache design](../system_design/scalability.md) — systems thinking transfers everywhere.

## Common Interview Questions

- Process vs thread - differences and when to use which.
- What is deadlock? Give the four conditions and a real example.
- Mutex vs semaphore.
- Explain paging and virtual memory.
- How does a context switch work?
- Producer-consumer problem with a bounded buffer.

## Common mistakes beginners make

- Saying semaphores and mutexes are identical (ownership is the difference).
- Listing deadlock conditions but failing to give a concrete two-lock example.
- Confusing paging with segmentation.
- Claiming threads are "faster" without mentioning the shared-memory danger.
- Forgetting TLB when explaining how paging stays fast.

## Quick revision summary

- Process = isolated heavyweight; thread = shared-memory lightweight.
- Scheduling: RR (responsiveness), SJF (waiting), MLFQ (real OSes).
- Deadlock needs all 4 conditions; break circular wait by ordering locks.
- Paging = virtual->physical via page tables + TLB; LRU/FIFO replacement.
- Mutex = owned binary lock; semaphore = signalable counter.

## Tips and Edge Cases

- Give real examples: deadlock with two locks (A then B in both threads), producer-consumer with a queue.
- Mention that "threads share address space" is the root of both their speed and their danger.
- For scheduling, compare algorithms by metrics (throughput, turnaround, waiting, response).
- Expect follow-ups that tie OS to system design (thread pools, async IO, how a web server handles 10k connections).

## Further Reading

- [Operating Systems - GeeksforGeeks](https://www.geeksforgeeks.org/operating-systems/) - Complete topic index.
- [Operating System - Wikipedia](https://en.wikipedia.org/wiki/Operating_system) - Conceptual overview.
- [Deadlock - Wikipedia](https://en.wikipedia.org/wiki/Deadlock) - Conditions and handling.
- [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/) - The best free OS textbook.

## Related Topics

- [dbms_internals.md](dbms_internals.md)
- [computer_networks.md](computer_networks.md)
- [scalability.md](../system_design/scalability.md)

*Generated by job-prep-cli on 2026-08-05.*
