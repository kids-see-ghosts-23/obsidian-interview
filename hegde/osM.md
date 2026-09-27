---
share_link: https://share.note.sx/2bqlw9z6#34CCvYcOxJZLKJSTKjtzmjbz1ydtzuXkBhbF0tDwfuQ
share_updated: 2026-09-24T20:23:54+05:30
---
# Operating System MCQs

> Transcribed from `osM.pdf`. The PDF provides 9 MCQ sections; every MCQ and the answer shown in the PDF are included below. Answers are placed immediately after each question.

## Introduction to Operating System

### 1. What is the primary function of an Operating System?

- **A.** Store user data
- **B.** Act as an interface between user and hardware
- **C.** Perform calculations
- **D.** Provide internet access

**Answer: B. Act as an interface between user and hardware**

### 2. Which of the following is a type of real-time system?

- **A.** Windows 10
- **B.** MS-DOS
- **C.** Airbag deployment system
- **D.** Android

**Answer: C. Airbag deployment system**

### 3. In which mode does the OS have full access to hardware?

- **A.** User Mode
- **B.** Safe Mode
- **C.** Kernel Mode
- **D.** BIOS Mode

**Answer: C. Kernel Mode**

### 4. A batch processing OS is best suited for:

- **A.** Gaming
- **B.** Real-time response
- **C.** Processing payrolls
- **D.** Video calling

**Answer: C. Processing payrolls**

### 5. What is multiprogramming?

- **A.** Running programs in sequence
- **B.** Running many programs with only one in memory
- **C.** Keeping multiple programs in memory to utilize CPU efficiently
- **D.** Running only one program at a time

**Answer: C. Keeping multiple programs in memory to utilize CPU efficiently**

### 6. A single process OS can?

- **A.** Run multiple applications
- **B.** Only run one program at a time
- **C.** Schedule tasks concurrently
- **D.** Support real-time applications

**Answer: B. Only run one program at a time**

### 7. Multitasking allows a user to?

- **A.** Switch between OSes
- **B.** Run multiple programs at once
- **C.** Use the OS without memory
- **D.** Access admin features

**Answer: B. Run multiple programs at once**

### 8. Which OS structure runs everything in a single large kernel?

- **A.** Microkernel
- **B.** Modular
- **C.** Monolithic
- **D.** Layered

**Answer: C. Monolithic**

### 9. Distributed systems are designed to?

- **A.** Operate on a single device
- **B.** Manage databases
- **C.** Coordinate multiple machines as one system
- **D.** Replace cloud computing

**Answer: C. Coordinate multiple machines as one system**

### 10. What is a system call?

- **A.** A call made to another computer
- **B.** An API for games
- **C.** A way for programs to request services from the OS
- **D.** A method to access kernel services from user programs

**Answer: C. A way for programs to request services from the OS**

### 11. What does a microkernel do differently than a monolithic kernel?

- **A.** Runs everything in one block
- **B.** Provides all services in kernel mode
- **C.** Runs minimal services in kernel mode
- **D.** Doesn’t use memory

**Answer: C. Runs minimal services in kernel mode**

### 12. In which mode do applications typically run?

- **A.** Admin Mode
- **B.** Kernel Mode
- **C.** Safe Mode
- **D.** User Mode

**Answer: D. User Mode**

### 13. Which OS type is best for controlling industrial robots?

- **A.** Batch OS
- **B.** Time-sharing OS
- **C.** Real-Time OS
- **D.** Multiprogramming OS

**Answer: C. Real-Time OS**

### 14. An operating system that switches rapidly between tasks is?

- **A.** Batch processing
- **B.** Single user
- **C.** Time-sharing
- **D.** Real-time

**Answer: C. Time-sharing**

### 15. APIs in OS are used to?

- **A.** Store data
- **B.** Develop UI
- **C.** Access hardware directly
- **D.** Allow programs to use OS services

**Answer: D. Allow programs to use OS services**

## Process Management

### 1. What is the primary difference between a process and a program?

- **A.** A process is stored on disk, while a program runs in memory
- **B.** A program is an active entity, while a process is a passive entity
- **C.** A program is a passive entity, while a process is an active entity
- **D.** Both are active entities

**Answer: C. A program is a passive entity, while a process is an active entity**

### 2. Which of the following best describes a process in an Operating System?

- **A.** A system call made by the OS
- **B.** A static sequence of instructions
- **C.** An executing instance of a program
- **D.** A hardware-level operation

**Answer: C. An executing instance of a program**

### 3. Which of the following is not a part of the Process Control Block (PCB)?

- **A.** CPU registers
- **B.** Program counter
- **C.** Stack pointer
- **D.** Instruction Set Architecture (ISA)

**Answer: D. Instruction Set Architecture (ISA)**

### 4. When a context switch occurs, what happens to the PCB of the currently running process?

- **A.** It is deleted
- **B.** It is updated and stored
- **C.** It is moved to user space
- **D.** It is flushed from memory

**Answer: B. It is updated and stored**

### 5. What is the correct sequence of process states in its lifecycle?

- **A.** Ready → Running → Terminated → Waiting
- **B.** New → Ready → Running → Waiting → Terminated
- **C.** Running → New → Waiting → Terminated
- **D.** Ready → Waiting → Running → Terminated

**Answer: B. New → Ready → Running → Waiting → Terminated**

### 6. A process is in the waiting state when:

- **A.** It is waiting to be assigned to the CPU
- **B.** It is executing
- **C.** It is waiting for I/O operation to complete
- **D.** It is being terminated

**Answer: C. It is waiting for I/O operation to complete**

### 7. Which of the following is true about threads?

- **A.** Threads have separate code and data segments
- **B.** Each thread has its own PCB
- **C.** Threads share code, data, and open files
- **D.** Threads have less overhead than processes

**Answer: C. Threads share code, data, and open files**

### 8. Which component is unique to each thread and not shared?

- **A.** Code section
- **B.** Data segment
- **C.** Open files
- **D.** Stack

**Answer: D. Stack**

### 9. Which of the following statements is true about threads vs processes?

- **A.** Context switching between threads is more expensive than between processes
- **B.** Threads do not support parallelism
- **C.** Threads are lighter and share the same memory space
- **D.** Processes are preferred over threads for concurrent tasks

**Answer: C. Threads are lighter and share the same memory space**

### 10. What is one advantage of user-level threads over kernel-level threads?

- **A.** Better CPU utilization
- **B.** Kernel handles scheduling
- **C.** Faster context switching
- **D.** Direct access to hardware

**Answer: C. Faster context switching**

### 11. In kernel-level threads, the thread management is done by:

- **A.** Application developer
- **B.** Operating System
- **C.** Compiler
- **D.** Virtual machine

**Answer: B. Operating System**

### 12. Which multithreading model maps many user threads to one kernel thread?

- **A.** One-to-One
- **B.** Many-to-Many
- **C.** Many-to-One
- **D.** Two-Level Model

**Answer: C. Many-to-One**

### 13. Which multithreading model allows the OS to create a sufficient number of kernel threads based on demand from user threads?

- **A.** Many-to-One
- **B.** One-to-One
- **C.** Many-to-Many
- **D.** Two-to-One

**Answer: C. Many-to-Many**

### 14. Context switching is:

- **A.** Creating a new process
- **B.** Saving and loading process state during a switch
- **C.** Deleting an existing thread
- **D.** Running two processes simultaneously

**Answer: B. Saving and loading process state during a switch**

### 15. A CPU-bound process:

- **A.** Spends most of its time doing I/O operations
- **B.** Requires minimal CPU and more I/O
- **C.** Frequently yields the CPU
- **D.** Spends most of its time performing computations

**Answer: D. Spends most of its time performing computations**

## CPU Scheduling

### 1. Which of the following determines the next process to be executed on the CPU?

- **A.** Long-term scheduler
- **B.** Short-term scheduler
- **C.** Dispatcher
- **D.** Medium-term scheduler

**Answer: B. Short-term scheduler**

### 2. Which of the following is true about CPU-bound processes?

- **A.** Spend most of the time waiting for I/O
- **B.** Always have higher priority
- **C.** Perform most of their operations using the CPU
- **D.** Require minimal CPU usage

**Answer: C. Perform most of their operations using the CPU**

### 3. Which component gives control of the CPU to the process selected by the scheduler?

- **A.** Long-term scheduler
- **B.** Dispatcher
- **C.** CPU controller
- **D.** Ready queue

**Answer: B. Dispatcher**

### 4. Which scheduling algorithm may lead to the convoy effect?

- **A.** First-Come, First-Served
- **B.** Shortest Job First
- **C.** Round Robin
- **D.** Priority Scheduling

**Answer: A. First-Come, First-Served**

### 5. Which algorithm gives the minimum average waiting time if all burst times are known?

- **A.** FCFS
- **B.** Shortest Job First
- **C.** Round Robin
- **D.** Priority Scheduling

**Answer: B. Shortest Job First**

### 6. In Round Robin, if the time quantum is too small, it leads to:

- **A.** Convoy effect
- **B.** Process starvation
- **C.** High context switching overhead
- **D.** Better performance

**Answer: C. High context switching overhead**

### 7. Which algorithm is preemptive and selects the process with the least remaining burst time?

- **A.** FCFS
- **B.** SJF
- **C.** Shortest Remaining Time First (SRTF)
- **D.** Round Robin

**Answer: C. Shortest Remaining Time First (SRTF)**

### 8. Which scheduling algorithm may cause starvation for low-priority processes?

- **A.** FCFS
- **B.** Round Robin
- **C.** Priority Scheduling
- **D.** SJF

**Answer: C. Priority Scheduling**

### 9. The scheduler that decides which job to admit into the system is called:

- **A.** Long-term scheduler
- **B.** Short-term scheduler
- **C.** Medium-term scheduler
- **D.** Dispatcher

**Answer: A. Long-term scheduler**

### 10. Which queue stores processes that are waiting to be assigned to the CPU?

- **A.** Job Queue
- **B.** Ready Queue
- **C.** Waiting Queue
- **D.** Device Queue

**Answer: B. Ready Queue**

### 11. Processes waiting for I/O are placed in the:

- **A.** Ready Queue
- **B.** Waiting Queue
- **C.** Swapped Queue
- **D.** CPU Queue

**Answer: B. Waiting Queue**

### 12. Which scheduler may suspend and swap out processes to manage memory?

- **A.** Long-term
- **B.** Medium-term
- **C.** Short-term
- **D.** I/O scheduler

**Answer: B. Medium-term**

### 13. In Multilevel Feedback Queue, processes can:

- **A.** Only run in one fixed queue
- **B.** Not change priority
- **C.** Move between queues based on behavior
- **D.** Only run once

**Answer: C. Move between queues based on behavior**

### 14. Which scheduling algorithm is best for time-sharing systems?

- **A.** FCFS
- **B.** Round Robin
- **C.** SJF
- **D.** Priority Scheduling

**Answer: B. Round Robin**

### 15. A major disadvantage of SJF is:

- **A.** High overhead
- **B.** Starvation of longer processes
- **C.** Low CPU utilization
- **D.** Low throughput

**Answer: B. Starvation of longer processes**

### 16. A Gantt chart is used to show:

- **A.** Memory allocation
- **B.** I/O operations
- **C.** Process execution order over time
- **D.** Cache usage

**Answer: C. Process execution order over time**

### 17. Which of the following is NOT a CPU scheduling criterion?

- **A.** Turnaround time
- **B.** CPU utilization
- **C.** Throughput
- **D.** Disk space

**Answer: D. Disk space**

### 18. Aging in scheduling is used to:

- **A.** Refresh old processes
- **B.** Prevent starvation
- **C.** Increase time quantum
- **D.** Remove finished jobs

**Answer: B. Prevent starvation**

## Process Synchronization

### 1. What is the main purpose of process synchronization in an operating system?

- **A.** To increase memory size
- **B.** To avoid deadlocks
- **C.** To ensure correct sequence of execution when processes share resources
- **D.** To reduce context switch time

**Answer: C. To ensure correct sequence of execution when processes share resources**

### 2. Which of the following describes a race condition?

- **A.** Two processes access different resources simultaneously
- **B.** A situation where concurrent access to shared data leads to unpredictable results depending on timing.
- **C.** A deadlock due to two processes waiting for each other
- **D.** A starvation scenario where one process never gets CPU time

**Answer: B. A situation where concurrent access to shared data leads to unpredictable results depending on timing.**

### 3. In process synchronization, the Critical Section is:

- **A.** The part of the OS code that handles system calls
- **B.** The segment where shared resources are accessed
- **C.** The waiting queue of the process
- **D.** The code segment responsible for I/O operations

**Answer: B. The segment where shared resources are accessed**

### 4. Which of the following is not a condition for a solution to the Critical Section Problem?

- **A.** Mutual Exclusion
- **B.** Deadlock Prevention
- **C.** Progress
- **D.** Bounded Waiting

**Answer: B. Deadlock Prevention**

### 5. Peterson’s Solution works for how many processes?

- **A.** Only one
- **B.** Two
- **C.** Any number of processes
- **D.** Exactly four

**Answer: B. Two**

### 6. The Bakery Algorithm is mainly designed to:

- **A.** Eliminate starvation in CPU scheduling
- **B.** Implement non-preemptive scheduling
- **C.** Ensure fair access to the critical section
- **D.** Detect and recover from deadlock

**Answer: C. Ensure fair access to the critical section**

### 7. A binary semaphore can have how many possible values?

- **A.** Any non-negative integer
- **B.** 0 and 1
- **C.** 1 and 2
- **D.** 0 and-1

**Answer: B. 0 and 1**

### 8. What distinguishes a counting semaphore from a binary semaphore?

- **A.** Binary semaphore allows multiple processes; counting allows only one
- **B.** Counting semaphore uses only 0 and 1
- **C.** Counting semaphore allows multiple instances of a resource
- **D.** Binary semaphore is implemented using mutex

**Answer: C. Counting semaphore allows multiple instances of a resource**

### 9. Which of the following hardware synchronization methods involves disabling interrupts?

- **A.** Compare and Swap
- **B.** Test and Set
- **C.** Spinlock
- **D.** Disable Interrupts

**Answer: D. Disable Interrupts**

### 10. The Test-and-Set instruction is used to:

- **A.** Enable interrupt handling
- **B.** Avoid deadlocks
- **C.** Set a flag to true and return its old value
- **D.** Schedule CPU for I/O bound processes

**Answer: C. Set a flag to true and return its old value**

### 11. In the Producer-Consumer problem, the shared buffer is used to:

- **A.** Store OS logs
- **B.** Communicate between kernel and hardware
- **C.** Synchronize output to printer
- **D.** Pass data between two processes using shared memory

**Answer: D. Pass data between two processes using shared memory**

### 12. What is the role of a mutex in synchronization?

- **A.** Used only for file protection
- **B.** Ensures exclusive access to shared resources
- **C.** Used to count waiting processes
- **D.** Terminates processes after execution

**Answer: B. Ensures exclusive access to shared resources**

### 13. A spinlock is most suitable when:

- **A.** Processes wait for a very long time
- **B.** Lock is expected to be held briefly
- **C.** Context switch overhead is negligible
- **D.** Multithreading is not supported

**Answer: B. Lock is expected to be held briefly**

### 14. A monitor in operating systems is:

- **A.** A physical device to watch processes
- **B.** A low-level hardware synchronization tool
- **C.** A high-level synchronization construct that provides mutual exclusion and condition synchronization
- **D.** Used only in single-threaded environments

**Answer: C. A high-level synchronization construct that provides mutual exclusion and condition synchronization**

### 15. What is the purpose of a condition variable inside a monitor?

- **A.** To lock critical sections
- **B.** To keep track of CPU-bound processes
- **C.** To block a process until a certain condition is true
- **D.** To switch the process to kernel mode

**Answer: C. To block a process until a certain condition is true**

## Deadlock

### 1. Which of the following best defines a deadlock in an operating system?

- **A.** A condition where a process uses excessive CPU time
- **B.** A set of processes are waiting for each other indefinitely for resources
- **C.** When all system resources are used simultaneously
- **D.** When a process completes execution without releasing resources

**Answer: B. A set of processes are waiting for each other indefinitely for resources**

### 2. Which of the following is not one of the necessary conditions for deadlock to occur?

- **A.** Mutual Exclusion
- **B.** Preemption
- **C.** Hold and Wait
- **D.** Circular Wait

**Answer: B. Preemption**

### 3. In the Hold and Wait condition for deadlock, a process:

- **A.** Must request all resources at once
- **B.** Is preempted from all held resources
- **C.** Is holding at least one resource and waiting to acquire others
- **D.** Cannot proceed unless all resources are released

**Answer: C. Is holding at least one resource and waiting to acquire others**

### 4. Which of the following strategies ensures deadlock prevention by avoiding Hold and Wait?

- **A.** Request all resources at once before execution
- **B.** Allow circular wait to form
- **C.** Use a timer to preempt processes
- **D.** Randomly assign resources to processes

**Answer: A. Request all resources at once before execution**

### 5. Which approach involves periodically checking for deadlocks by analyzing the system state?

- **A.** Deadlock Avoidance
- **B.** Deadlock Detection
- **C.** Deadlock Prevention
- **D.** Deadlock Ignorance

**Answer: B. Deadlock Detection**

### 6. What data structure is used in deadlock detection when each instance of a resource type is single?

- **A.** Wait-for Graph
- **B.** Linked List
- **C.** Resource Matrix
- **D.** Allocation Table

**Answer: A. Wait-for Graph**

### 7. Which statement correctly describes the Banker’s Algorithm?

- **A.** It is used to detect circular wait conditions
- **B.** It allocates resources to maximize CPU utilization
- **C.** It ensures the system stays in a safe state before granting a request
- **D.** It kills a process immediately if it causes a deadlock

**Answer: C. It ensures the system stays in a safe state before granting a request**

### 8. A system is said to be in a safe state if:

- **A.** Deadlock is currently occurring
- **B.** No process is executing
- **C.** There exists a sequence to allocate resources such that all processes complete
- **D.** At least one process has no allocated resource

**Answer: C. There exists a sequence to allocate resources such that all processes complete**

### 9. In the context of deadlock recovery, what does resource preemption involve?

- **A.** Waiting for user input to release resources
- **B.** Forcing a process to release its held resources
- **C.** Avoiding the allocation of requested resources
- **D.** Killing all blocked processes

**Answer: B. Forcing a process to release its held resources**

### 10. Which of the following is true about Resource Allocation Graphs (RAGs)?

- **A.** Cycles always indicate a deadlock
- **B.** A cycle in a RAG is a necessary but not sufficient condition for a deadlock if resources have multiple instances.
- **C.** They help prevent race conditions
- **D.** In RAGs, edges are only drawn from resources to processes

**Answer: B. A cycle in a RAG is a necessary but not sufficient condition for a deadlock if resources have multiple instances.**

## Inter-process Communication (IPC)

### 1. Which of the following is true about message passing in IPC?

- **A.** It allows processes to share the same memory space
- **B.** It requires processes to be on the same machine
- **C.** Communication occurs through sending and receiving messages
- **D.** It is faster than shared memory communication in all cases

**Answer: C. Communication occurs through sending and receiving messages**

### 2. What is a key advantage of shared memory over message passing?

- **A.** It offers better synchronization control
- **B.** It is more secure
- **C.** It avoids the need for synchronization
- **D.** It allows direct access to common data, leading to faster communication

**Answer: D. It allows direct access to common data, leading to faster communication**

### 3. Which IPC mechanism is unidirectional and used for parent-child communication?

- **A.** Socket
- **B.** FIFO
- **C.** Pipe
- **D.** Signal

**Answer: C. Pipe**

### 4. What distinguishes a FIFO (named pipe) from a regular pipe?

- **A.** FIFO can only be used within the same process
- **B.** FIFO allows communication between unrelated processes
- **C.** FIFO is bidirectional
- **D.** FIFO doesn’t require any file system support

**Answer: B. FIFO allows communication between unrelated processes**

### 5. Signals are typically used for:

- **A.** High-volume data transfer between processes
- **B.** Low-level process control and simple notifications
- **C.** Creating shared memory
- **D.** Managing sockets and FIFOs

**Answer: B. Low-level process control and simple notifications**

## Memory Management

### 1. What is the main purpose of memory management in an operating system?

- **A.** To compress memory usage
- **B.** To divide the CPU for multitasking
- **C.** To allocate and protect memory for processes
- **D.** To monitor hardware devices

**Answer: C. To allocate and protect memory for processes**

### 2. The Memory Management Unit (MMU) is responsible for:

- **A.** Handling cache replacement
- **B.** Translating logical addresses to physical addresses
- **C.** Managing disk fragmentation
- **D.** Swapping files

**Answer: B. Translating logical addresses to physical addresses**

### 3. Which address is generated by the CPU during a program’s execution?

- **A.** Physical address
- **B.** Logical address
- **C.** Virtual address
- **D.** Swap address

**Answer: B. Logical address**

### 4. Swapping is a technique where:

- **A.** Pages are locked in memory permanently
- **B.** The CPU is exchanged between processes
- **C.** A process is temporarily moved out of memory
- **D.** Memory is copied to the hard drive

**Answer: C. A process is temporarily moved out of memory**

### 5. In internal fragmentation, memory is wasted:

- **A.** Between allocated and free blocks
- **B.** Outside memory modules
- **C.** Within allocated memory blocks
- **D.** During disk I/O

**Answer: C. Within allocated memory blocks**

### 6. Which allocation strategy scans from the location of the last allocation?

- **A.** First Fit
- **B.** Best Fit
- **C.** Worst Fit
- **D.** Next Fit

**Answer: D. Next Fit**

### 7. In paging, a logical address is divided into:

- **A.** Page number and segment number
- **B.** Frame number and offset
- **C.** Page number and page offset
- **D.** Segment and offset

**Answer: C. Page number and page offset**

### 8. The page table stores:

- **A.** Physical memory addresses of processes
- **B.** Mapping of logical pages to physical frames
- **C.** Process execution time
- **D.** File descriptors

**Answer: B. Mapping of logical pages to physical frames**

### 9. What is the main function of the Translation Lookaside Buffer (TLB)?

- **A.** Handling disk swapping
- **B.** Reducing context switch time
- **C.** Caching recent page table entries
- **D.** Storing memory allocation algorithms

**Answer: C. Caching recent page table entries**

### 10. Which paging scheme uses a page table where each entry points to another page table?

- **A.** Segmentation
- **B.** Inverted Paging
- **C.** Multilevel Paging
- **D.** Direct Mapping

**Answer: C. Multilevel Paging**

### 11. In segmentation, a logical address consists of:

- **A.** Segment number and offset
- **B.** Page number and frame
- **C.** Block and byte
- **D.** Page and segment

**Answer: A. Segment number and offset**

### 12. Which of the following is true about segmented paging?

- **A.** Pages are divided into segments
- **B.** Segments are divided into pages
- **C.** It uses only virtual memory
- **D.** No page table is used

**Answer: B. Segments are divided into pages**

### 13. Which memory allocation method often causes the least internal fragmentation?

- **A.** Fixed partitioning
- **B.** Best Fit
- **C.** Worst Fit
- **D.** First Fit

**Answer: B. Best Fit**

### 14. What does virtual memory enable a process to do?

- **A.** Run without CPU access
- **B.** Access disk files directly
- **C.** Use more memory than physically available
- **D.** Disable swapping

**Answer: C. Use more memory than physically available**

### 15. In demand paging, pages are:

- **A.** Pre-loaded into memory
- **B.** Loaded only when needed
- **C.** Locked into cache
- **D.** Copied to a new address

**Answer: B. Loaded only when needed**

### 16. Which page replacement algorithm uses a queue and replaces the oldest page first?

- **A.** LRU
- **B.** Optimal
- **C.** FIFO
- **D.** Random

**Answer: C. FIFO**

### 17. Which page replacement algorithm uses future knowledge to minimize faults?

- **A.** FIFO
- **B.** Optimal
- **C.** LRU
- **D.** Random

**Answer: B. Optimal**

### 18. Thrashing occurs when:

- **A.** CPU overheats
- **B.** Cache is full
- **C.** The system spends most time swapping pages
- **D.** The TLB is invalid

**Answer: C. The system spends most time swapping pages**

### 19. What is the role of caching in memory management?

- **A.** It stores future predictions
- **B.** It replaces the page table
- **C.** It provides fast access to frequently used data
- **D.** It handles segmentation

**Answer: C. It provides fast access to frequently used data**

### 20. What is the purpose of overlay in memory management?

- **A.** To implement page tables
- **B.** To allow execution of large programs in small memory
- **C.** To avoid fragmentation
- **D.** To enhance CPU speed

**Answer: B. To allow execution of large programs in small memory**

## File Systems

### 1. What is the primary purpose of a file system in an operating system?

- **A.** To compress data for storage
- **B.** To allocate CPU time
- **C.** To manage how data is stored and retrieved
- **D.** To enhance security

**Answer: C. To manage how data is stored and retrieved**

### 2. Which of the following is a major advantage of using a file system?

- **A.** Unlimited memory allocation
- **B.** Direct hardware access
- **C.** Organized data storage and access
- **D.** Reduced execution time

**Answer: C. Organized data storage and access**

### 3. A key disadvantage of file systems is:

- **A.** Easy multi-user access
- **B.** File corruption risks
- **C.** Fixed file size
- **D.** Automatic sorting of files

**Answer: B. File corruption risks**

### 4. The access time, modification time, and permissions of a file are all examples of:

- **A.** File structure
- **B.** File attributes
- **C.** File types
- **D.** File extensions

**Answer: B. File attributes**

### 5. In sequential access file method:

- **A.** Records can be accessed in any order
- **B.** Each record has a unique index
- **C.** Records are accessed one by one, in order
- **D.** Records can be accessed using offset.

**Answer: C. Records are accessed one by one, in order**

### 6. Which access method allows direct jump to any block of a file?

- **A.** Indexed
- **B.** Sequential
- **C.** Tree-based
- **D.** Paged

**Answer: A. Indexed**

### 7. Indexed access is most efficient when:

- **A.** Accessing records randomly
- **B.** Appending data continuously
- **C.** Using fixed-length records
- **D.** Accessing large directories

**Answer: A. Accessing records randomly**

### 8. In the single-level directory structure:

- **A.** Each user has their own directory
- **B.** Directories form a tree
- **C.** All files are placed in one directory
- **D.** Files can be nested

**Answer: C. All files are placed in one directory**

### 9. Which directory structure allows efficient searching and shared subdirectories?

- **A.** Single-level
- **B.** Two-level
- **C.** Tree
- **D.** DAG (Directed Acyclic Graph)

**Answer: D. DAG (Directed Acyclic Graph)**

### 10. A special file in a file system refers to:

- **A.** A password-protected file
- **B.** A file used for backups
- **C.** Device files that represent hardware
- **D.** Encrypted text files

**Answer: C. Device files that represent hardware**

### 11. In contiguous allocation, a file:

- **A.** Is stored in separate disk sectors
- **B.** Can be stored in any available block
- **C.** Occupies a sequence of adjacent blocks
- **D.** Is allocated using a hash table

**Answer: C. Occupies a sequence of adjacent blocks**

### 12. What is a major problem with linked allocation?

- **A.** It wastes memory
- **B.** It requires large tables
- **C.** Random access is inefficient/slow
- **D.** Files cannot be modified

**Answer: C. Random access is inefficient/slow**

### 13. In indexed allocation, each file has:

- **A.** A pointer to the first block
- **B.** A linked list of blocks
- **C.** An index block containing pointers to all data blocks
- **D.** A tree of block numbers

**Answer: C. An index block containing pointers to all data blocks**

### 14. Which of the following is not a free space management technique?

- **A.** Bit vector
- **B.** Grouping
- **C.** Paging
- **D.** Counting

**Answer: C. Paging**

### 15. In Unix file systems, the mount operation is used to:

- **A.** Compress files
- **B.** Rename a file
- **C.** Make a file system accessible under a directory
- **D.** Format the disk

**Answer: C. Make a file system accessible under a directory**

## Disk Management

### 1. What is the primary purpose of disk management in an operating system?

- **A.** To manage RAM allocation
- **B.** To control access to CPU registers
- **C.** To manage storage devices and data organization
- **D.** To schedule processes

**Answer: C. To manage storage devices and data organization**

### 2. Which of the following is not a component of disk structure?

- **A.** Platter
- **B.** Track
- **C.** Sector
- **D.** Register

**Answer: D. Register**

### 3. What does disk management do in an OS?

- **A.** Controls CPU frequency
- **B.** Handles memory paging
- **C.** Manages disk formatting, partitioning, and file system handling
- **D.** Schedules I/O interrupts

**Answer: C. Manages disk formatting, partitioning, and file system handling**

### 4. In the context of disk scheduling, seek time refers to:

- **A.** Time to transfer data from disk to memory
- **B.** Time to locate the correct sector on a track
- **C.** Time to rotate the disk under the read/write head
- **D.** Time to move the read/write head to the correct track

**Answer: D. Time to move the read/write head to the correct track**

### 5. Which of the following is a disk scheduling algorithm that processes requests in the order they arrive?

- **A.** SSTF
- **B.** SCAN
- **C.** FCFS
- **D.** C-LOOK

**Answer: C. FCFS**

### 6. Which algorithm selects the disk I/O request closest to the current head position?

- **A.** FCFS
- **B.** SSTF
- **C.** C-SCAN
- **D.** LOOK

**Answer: B. SSTF**

### 7. Which disk scheduling algorithm moves the head in one direction, servicing requests, and then reverses direction?

- **A.** LOOK
- **B.** SSTF
- **C.** SCAN
- **D.** C-LOOK

**Answer: C. SCAN**

### 8. The C-SCAN algorithm differs from SCAN in that:

- **A.** It services requests only in one direction and jumps to the start
- **B.** It ignores all incoming I/O requests
- **C.** It sorts requests in ascending order
- **D.** It provides better seek time than SSTF in all cases

**Answer: A. It services requests only in one direction and jumps to the start**

### 9. In the LOOK algorithm, the disk arm:

- **A.** Goes to the end of the disk before reversing
- **B.** Stops where there are no further requests in the current direction
- **C.** Ignores the last track
- **D.** Moves continuously without reversing

**Answer: B. Stops where there are no further requests in the current direction**

### 10. Which of the following algorithms is designed to reduce starvation in disk scheduling?

- **A.** FCFS
- **B.** SSTF
- **C.** SCAN
- **D.** Random

**Answer: C. SCAN**
