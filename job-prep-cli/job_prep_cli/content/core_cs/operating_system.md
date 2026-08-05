# Operating Systems

OS questions are a guaranteed section of 15-20 LPA interviews at Amazon, Google and Flipkart. Focus on processes/threads, synchronization, deadlock, and memory management - the topics interviewers actually ask.

## Processes vs threads

- **Process**: an isolated execution unit with its own address space, file descriptors and PCB (process control block). Context switch is expensive (kernel mode, TLB/cache flush).
- **Thread**: a lightweight unit inside a process; threads share the process's address space and resources, each has its own stack and registers. Context switch is cheap.
- Process communication: pipes, shared memory, message queues, sockets. Threads communicate through shared memory (with synchronization!).
- Models: many-to-one, one-to-one, many-to-many user/kernel thread mapping.

## Scheduling algorithms

- **FCFS**: first come first served - convoy effect.
- **SJF / SRTF**: shortest job first - optimal average waiting time but needs future knowledge.
- **Round Robin**: fixed time quantum, fair, great responsiveness - most real systems use variants.
- **Priority scheduling**: starvation risk -> aging.
- **MLFQ**: multiple queues with priorities and time slices - used in real OSes.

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

## Deadlock

Four necessary conditions (all must hold): **mutual exclusion, hold and wait, no preemption, circular wait**.

- **Prevention**: break one condition (e.g., acquire locks in a fixed global order to break circular wait).
- **Avoidance**: Banker's algorithm - refuse allocations that could lead to deadlock.
- **Detection/recovery**: wait-for graph cycles; kill or rollback processes.

## Memory management

- **Paging**: fixed-size pages mapped via page tables; virtual to physical translation; TLB caches translations.
- **Virtual memory**: address space larger than RAM; pages swapped to disk - enables overcommit and isolation.
- **Page replacement**: FIFO, LRU, Optimal (Belady's anomaly: FIFO can page fault more with more frames).
- **Segmentation**: variable-size segments; fragmented.
- **Thrashing**: too much swapping, throughput collapses.

## Common interview questions

- Process vs thread - differences and when to use which.
- What is deadlock? Give the four conditions and a real example.
- Mutex vs semaphore.
- Explain paging and virtual memory.
- How does a context switch work?
- Producer-consumer problem with a bounded buffer.

## Tips and edge cases

- Give real examples: deadlock with two locks (A then B in both threads), producer-consumer with a queue.
- Mention that "threads share address space" is the root of both their speed and their danger.
- For scheduling, compare algorithms by metrics (throughput, turnaround, waiting, response).
- Expect follow-ups that tie OS to system design (thread pools, async IO, how a web server handles 10k connections).

## Further Reading

- [Operating Systems - GeeksforGeeks](https://www.geeksforgeeks.org/operating-systems/) - Complete topic index.
- [Operating System - Wikipedia](https://en.wikipedia.org/wiki/Operating_system) - Conceptual overview.
- [Deadlock - Wikipedia](https://en.wikipedia.org/wiki/Deadlock) - Conditions and handling.
- [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/) - The best free OS textbook.
