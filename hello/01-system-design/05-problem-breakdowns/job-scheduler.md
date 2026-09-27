---
title: "Design a Distributed Job Scheduler Like Airflow"
source: https://www.hellointerview.com/learn/system-design/problem-breakdowns/job-scheduler
course: system-design
scraped: 2026-09-12
---

# Design a Distributed Job Scheduler Like Airflow

Premium video

Sign in & purchase Premium to watch the full video.

### Understanding the Problem

**⏰ What is a Job Scheduler**
A job scheduler is a program that automatically schedules and executes jobs at specified times or intervals. It is used to automate repetitive tasks, run scheduled maintenance, or execute batch processes.

There are two key terms worth defining before we jump into solving the problem:

- **Task**: A task is the abstract concept of work to be done. For example, "send an email". Tasks are reusable and can be executed multiple times by different jobs.
- **Job**: A job is an instance of a task. It is made up of the task to be executed, the schedule for when the task should be executed, and parameters needed to execute the task. For example, if the task is "send an email" then a job could be "send an email to [john@example.com](https://www.hellointerview.commailto:john@example.com) at 10:00 AM Friday".

The main responsibility of a job scheduler is to take a set of jobs and execute them according to the schedule.

#### Functional Requirements

**Core Requirements**

1. Users should be able to schedule jobs to be executed immediately, at a future date, or on a recurring schedule (ie. "every day at 10:00 AM").
2. Users should be able monitor the status of their jobs.

**Below the line (out of scope)**

- Users should be able to cancel or reschedule jobs.

What are the non-functional requirements of the system?

Try it yourself first

We recommend you to practice the question yourself first to get instant personalized feedback as you go.

#### Non-Functional Requirements

Now is a good time to ask about the scale of the system in your interview. If I were your interviewer, I would explain that the system should be able to execute 10k jobs per second.
