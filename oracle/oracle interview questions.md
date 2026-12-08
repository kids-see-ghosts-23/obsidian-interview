# Oracle Associate Consultant (India) - Actual Interview Questions Asked

> Compiled from real candidate interview experiences published for Oracle / Oracle Financial Services Software (OFSS) Associate Consultant roles in India, plus the Associate Consultant JD that mentions AI/ML, GenAI, Python/Java, SQL and REST APIs.
> Every question below is tagged with the source it came from. Short tags are expanded in the Reference Key at the bottom.
> Note: the Associate Consultant title is used by both Oracle India (Hyderabad, Bengaluru, Mumbai, Pune, Chennai) and OFSS (its financial software arm). The process is the same shape: online assessment, then 2 technical rounds, then managerial/HR.

---

## 1. Selection process (what candidates actually reported)

| Stage | What happened | Source |
|---|---|---|
| Online assessment | 90-120 min on HackerRank or Oracle's own proctored platform. Sections: coding (2 problems), REST API (1), DBMS/SQL (1), MCQs (OS, DBMS, DSA, OOP, pseudocode), aptitude, verbal. Sometimes 2 subjective written questions ("biggest achievement", "why Oracle"). | GfG-OC, GfG-OFSS, OFSS-MUM, FC |
| Technical round 1 | 25-45 min. Intro, resume/projects, OOP, Java, DSA, live coding on shared screen. | GfG-42, OFSS-MUM, GfG-JP |
| Technical round 2 | 30-45 min. SQL, DBMS, deeper project questions, more coding, sometimes ER diagram. | GfG-VC, OFSS-MUM, GfG-JP |
| Managerial / HR | 15-30 min. Project depth, relocation, career goals, "Why Oracle", sometimes finance-domain questions. | GfG-42, GfG-VC, GfG-JP |

Important report: in one on-campus drive 1200 students sat the test and only 42 reached the interviews, mostly eliminated by the REST API question. Source: GfG-OC.

---

## 2. Online assessment - reported content

| Question / topic | Source |
|---|---|
| 2 coding problems + 1 REST API problem + 1 DBMS question + 5 MCQs (OS, pseudocode, DBMS) | GfG-OC |
| Coding question on string subsequence | GfG-JP |
| Aptitude: profit-loss, series, mathematics, data interpretation, comprehension | GfG-JP |
| MCQs: OS, Computer Networks, Oracle software, DBMS and SQL | GfG-JP |
| Flowchart problems (given an algorithm, choose what comes at a step) | GfG-42, OFSS-MUM |
| Output questions on AVL tree, BST, C++ | GfG-42 |
| Reading comprehension and basic grammar | GfG-42 |
| 2 subjective written questions: "What is your biggest achievement?", "Why do you wish to join Oracle?" | OFSS-MUM |
| REST API task: fetch from an endpoint and parse JSON (HackerRank has a REST API section) | ACEROUND |
| SQL query with joins or aggregation | FC, WHIS |
| Medium array/string/hashmap coding problem | FC, WHIS |

Oracle-specific trap reported repeatedly: **you cannot go back to an earlier question once you move on.** Pace yourself. Source: FC.

---

## 3. Technical interview - questions actually asked

### 3.1 OOP and Java

| Question | Source |
|---|---|
| What is OOP? Explain the four pillars | GfG-42, AMB |
| Explain the four pillars of OOPs, their significance, and how they are used | AMB |
| Explain all OOP concepts in Java | OFSS-MUM |
| Difference between Java and C++ | GfG-42 |
| What is multithreading in Java? How do you achieve it? | GfG-42, OFSS-MUM |
| JDK architecture | OFSS-MUM |
| What are collections in Java? | OFSS-MUM |
| Can you have a try block without a catch block? When does the finally block execute? | OFSS-MUM |
| What is the finalize() method in Java? | OFSS-MUM |
| Java OOP questions with examples | GLASS-AAE, FC |

### 3.2 Data structures and algorithms

| Question | Source |
|---|---|
| What is a linked list? | GfG-42 |
| Difference between arrays and linked lists | OFSS-MUM |
| What are the different types of data structures? | OFSS-MUM |
| Write code to insert an element into a sorted linked list (no editor) | OFSS-MUM |
| Memory management in a dynamic linked list: why is deallocation from heap important when using pointers? Why not use an array instead? | GfG-VC |
| Linked list, queues and pointers questions | GfG-VC |
| Reverse a string using different methods | GfG-OC |
| Write binary search | GfG-OC |
| Write Fibonacci code | GfG-JP |
| Write any sorting algorithm (candidate chose merge sort) | OFSS-MUM |
| What is hashing? | OFSS-MUM |
| What is the difference between an AVL tree and a red-black tree? | FC |
| Find the second largest element in an array | TRYREH |
| Reverse a linked list | TRYREH |
| Find duplicates in an array | TRYREH |
| Longest common subsequence | FC |
| Implement LRU Cache | TRYREH |
| 2 medium DSA problems in one high-level round | JTV |

### 3.3 SQL and DBMS

| Question | Source |
|---|---|
| Difference between Union and Join | GfG-42 |
| Write a query using join on two given tables | GfG-42 |
| How do you select unique values from a column? | GfG-VC |
| How do you select and display the 3rd, 4th and 5th largest values in a column? | GfG-VC |
| DDL queries (candidate answered DML by mistake) | GfG-VC |
| Write a query to fetch salaries of employees working in a department where the number of employees is greater than 3 | GfG-OC |
| Explain DDL and DML statements with examples | OFSS-MUM |
| What are primary and secondary indexes in DBMS? | OFSS-MUM |
| Given two tables, write a query (join) | GfG-42 |
| Query to store data in MySQL, then follow-ups: how would you do it in MongoDB? | GfG-JP |
| Difference between XML and JSON, and why JSON is needed | GfG-JP |
| Describe how to store data in a MySQL database (query given) | GfG-JP |
| What are ACID properties? | FC |
| What is an index? When can an index make performance worse? | FC |
| What is normalization? Explain its types | FRAI, TB |
| Difference between primary key and foreign key | TB, FRAI |
| Difference between unique constraint and primary key | TB |
| Difference between a view and a materialized view | TB |
| Difference between a procedure and a function | TB |
| What is a cursor in Oracle and how does it work? | TB |
| How do you prevent SQL injection? | TB |
| Write a query to display employees whose salary is greater than the average salary | TB |
| PL/SQL: write a factorial program | TB |
| PL/SQL: write a function that takes a and b and returns their sum | TB |

### 3.4 OS, Networks, SDLC, testing

| Question | Source |
|---|---|
| What is a process in OS? | GfG-42 |
| Explain deadlocks and how to resolve them; explain the banker's algorithm | GfG-VC |
| What are threads and processes? | FC |
| What is SDLC? Explain it | GfG-42 |
| Explain your project again through SDLC phases (mostly requirement gathering) | GfG-42 |
| What is testing? What is unit testing? How did you test in your project? | GfG-42 |
| What is Black Box testing? | GfG-JP |
| Difference between verification and validation | GfG-JP |
| What is the waterfall model? Give a real-life example | GfG-JP |
| Do you know data warehouses? (candidate did not) | GfG-JP |
| What is entropy? (statistics/probability, candidate did not know) | GfG-JP |
| Draw an ER diagram for "student learning subjects" and explain it | GfG-JP |
| Draw an ER diagram for your project | OFSS-MUM |
| What is Jira? | GfG-JP |
| What different server technologies do you know? | OFSS-MUM |

### 3.5 Project / resume questions

| Question | Source |
|---|---|
| Introduce yourself | all experiences |
| Explain any internship you did | OFSS-MUM, GfG-JP |
| Explain a project you did. Why did you choose it? Where did the idea come from? | GfG-OC |
| What algorithms did you use in your project? | GfG-OC |
| What did you learn from your projects beyond academics? What resources did you use? | GfG-OC |
| Which API did you use in your project? How exactly is it used, which service, how many requests in the free tier, cost of the paid version? | GfG-VC |
| Explain a project in detail (interviewer picked one he liked) | GfG-VC |
| Questions about internship experience, Jira role, sprint work | GfG-JP |

### 3.6 Finance-domain questions (OFSS banking products)

| Question | Source |
|---|---|
| How does the process of a loan work? | GfG-JP |
| How does a credit card work? What happens if a person does not pay on time? | GfG-JP |
| Do you know Oracle FLEXCUBE? | GfG-JP |

---

## 4. Coding questions - exact list

| Problem | Round | Source |
|---|---|---|
| Reverse a string using different methods | Technical | GfG-OC |
| Binary search | Technical | GfG-OC |
| SQL: employees in departments with more than 3 employees | Technical | GfG-OC |
| Fibonacci | Technical | GfG-JP |
| Insert into sorted linked list (no editor) | Technical | OFSS-MUM |
| Merge sort (or any sort) | Technical | OFSS-MUM |
| Count occurrences of every letter in a string (C++) | Technical | GfG-VC |
| String subsequence | Online assessment | GfG-JP |
| Swap two variables without a temp variable | Technical | QUORA |
| 4 small coding questions including swap | Technical | GLASS-AAE |
| Whiteboard: 2 questions, one needs O(n) optimal solution | Technical | GLASS-AAE |

---

## 5. Managerial / HR questions actually asked

| Question | Source |
|---|---|
| Tell me about yourself | GfG-42, all |
| What attracts you most towards IT? | GfG-42 |
| What are your strengths and weaknesses? | GfG-42, FC |
| What problems have you faced in life and how did you tackle them? | GfG-42 |
| Why Oracle? | GfG-42, FC |
| How long are you planning to work with us? | GfG-42 |
| Where do you see yourself in 5 years? | GfG-42, GfG-JP |
| Are you willing to relocate? | GfG-VC, FC |
| What does the job profile entail, in your opinion? | GfG-VC |
| What is the most important quality this job needs, in your opinion? | GfG-VC |
| Narrate your education journey from 1st standard to now, concisely | GfG-VC |
| What are your hobbies? | GfG-VC, GfG-JP |
| Do you have any questions for us? | GfG-42, GfG-VC, GfG-JP |

---

## 6. AI/ML and Generative AI questions reported (or highly likely for this JD)

The JD specifically asks for AI/ML fundamentals, GenAI concepts, prompt engineering, and a POC. These come from Oracle AI/ML interview reports and general GenAI interview banks:

| Question | Source |
|---|---|
| Difference between supervised and unsupervised learning | IQUERY |
| Common ML algorithms and when to use them | IQUERY |
| Walk me through a recent ML project. Why this algorithm? What were the trade-offs? | LINKJOB |
| What takes the most time in an ML pipeline? How do you handle missing values and noisy data? | LINKJOB |
| Which metrics did you use (Accuracy, F1, AUC, BLEU) and why? | LINKJOB |
| How was the model deployed? What were A/B test results? How did you address latency? | LINKJOB |
| Bias-variance trade-off: how do you diagnose it and fix it? | LINKJOB |
| Transformer architecture and attention mechanism | LINKJOB |
| Fine-tuning strategies like PEFT and LoRA | LINKJOB |
| RAG workflows and vector databases | LINKJOB |
| What is DPO vs RLHF? | FRAI |
| How do you handle data imbalance or model drift in production on OCI? | LINKJOB |
| What are the components of a RAG pipeline? | SCALER |
| RAG vs fine-tuning vs prompt engineering - compare | SCALER |
| How would you chunk and embed documents in Python? | SCALER |
| How do you manage prompts and parse/validate outputs in code? | SCALER |
| How do you troubleshoot hallucinations in a RAG pipeline? | YT-GENAI |

---

## 7. Reference Key

| Tag | Full source |
|---|---|
| GfG-42 | GeeksforGeeks - Oracle Interview Experience Set 42 (OFSS for Associate Consultant): https://www.geeksforgeeks.org/interview-experiences/oracle-interview-experience-set-42-ofss-for-associate-consultant |
| GfG-VC | GeeksforGeeks - Oracle Interview Experience for Associate Consultant: https://www.geeksforgeeks.org/interview-experiences/oracle-interview-experience-for-associate-consultant |
| GfG-OC | GeeksforGeeks - Oracle Interview Experience for Associate Consultant (On-Campus): https://www.geeksforgeeks.org/interview-experiences/oracle-interview-experience-for-associate-consultant-on-campus |
| OFSS-MUM | GeeksforGeeks - OFSS Interview Experience for Associate Consultant (Mumbai): https://www.geeksforgeeks.org/interview-experiences/ofss-interview-experience-for-associate-consultant |
| GfG-JP | GeeksforGeeks - Oracle Financial Software Services Interview Experience, Associate Consultant, Full Time (JIIT Noida): https://www.geeksforgeeks.org/interview-experiences/oracle-financial-software-services-interview-experience-associate-consultant-full-time |
| FC | FundoCareer - Oracle Interview Questions 2026, OFSS Associate Consultant and MTS Fresher Guide: https://www.fundocareer.com/blog/interview-guides/oracle-interview-questions-2026 |
| WHIS | Whis-AI - Oracle (India) Interview Guide 2026: https://whis-ai.com/interview-guides/oracle-india |
| GLASS-AAE | Glassdoor - Oracle Associate Applications Engineer Interview Questions: https://www.glassdoor.com/Interview/Oracle-Associate-Applications-Engineer-Interview-Questions-EI_IE1737.0,6_KO7,38.htm |
| QUORA | Quora - Oracle India experienced candidate interview experiences: https://www.quora.com/What-are-peoples-interview-experiences-in-Oracle-India-as-an-experienced-candidate |
| AMB | AmbitionBox - Oracle Associate Consultant Interview Questions: https://www.ambitionbox.com/interviews/oracle-interview-questions/associate-consultant |
| ACEROUND | AceRound - Oracle and PayPal Fresher Interview Process in India: https://www.aceround.app/blog/oracle-paypal-fresher-interview-process-india |
| TRYREH | TryRehearsal - Oracle Interview Guide 2026: https://www.tryrehearsal.ai/company-interviews/oracle-interview-guide |
| FRAI | FinalRoundAI - Oracle Database Interview Questions: https://www.finalroundai.com/blog/oracle-database-interview-questions |
| TB | Testbook - 50+ Oracle Interview Questions: https://testbook.com/interview/oracle-interview-questions |
| IQUERY | InterviewQuery - Oracle Machine Learning Engineer Interview Questions: https://interviewquery.com/interview-guides/oracle-machine-learning-engineer |
| LINKJOB | LinkJob - Oracle ML Interview Experience and Tips 2026: https://www.linkjob.ai/interview-questions/oracle-machine-learning-interview |
| SCALER | Scaler - 50+ Generative AI Interview Questions and Answers: https://www.scaler.com/topics/generative-ai-interview-questions-answers |
| YT-GENAI | YouTube - Oracle Cloud Generative AI Engineer Interview Questions and Answers: https://www.youtube.com/watch?v=zxulaVQkkAY |
| JTV | Jointaro - Oracle Interview Questions 2025: https://www.jointaro.com/interviews/companies/oracle |
| JD-2026 | PlacementDrive - Oracle Associate Consultant 2026 JD (Req 327954): https://placementdrive.in/job/oracle-recruitment-assoc-consultant-2026 |
| APUZZ | Apuzz - Oracle Hiring Freshers 2026, Associate Consultant, Hyderabad: https://apuzz.com/oracle-hiring |

Official Oracle careers portal: https://www.oracle.com/careers/
Oracle RAG reference (for the GenAI part): https://www.oracle.com/artificial-intelligence/generative-ai/retrieval-augmented-generation-rag
Oracle Select AI RAG blog: https://blogs.oracle.com/machinelearning/indatabase-retrieval-augmented-generation-rag-using-oracle-autonomous-database-select-ai
