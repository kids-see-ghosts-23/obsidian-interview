---
title: "Design a Metrics Monitoring Platform like Datadog"
source: https://www.hellointerview.com/learn/system-design/problem-breakdowns/metrics-monitoring
course: system-design
scraped: 2026-09-12
---

# Design a Metrics Monitoring Platform like Datadog

Premium video

Sign in & purchase Premium to watch the full video.

### Understanding the Problem

**📊 What is a Metrics Monitoring Platform?**
A metrics monitoring platform collects performance data (CPU, memory, throughput, latency) from servers and services, stores it as time-series data, visualizes it on dashboards, and triggers alerts when thresholds are breached. Think Datadog, Prometheus/Grafana, or AWS CloudWatch. This is infrastructure that engineers rely on to understand system health and respond to incidents.

#### Functional Requirements

We'll start our discussion by trying to tease out from our interviewer what the system needs to be able to do. Even though a metrics monitoring system is simple at face-value (collect metrics, store them, query them, etc.) there's a lot of potential complexity here so we want to narrow things down.

**Core Requirements**

1. The platform should be able to ingest metrics (CPU, memory, latency, custom counters) from services
2. Users should be able to query and visualize metrics on dashboards with filters, aggregations, and time ranges
3. Users should be able to define alert rules with thresholds over time windows (e.g., "alert if p99 latency > 500ms for 5 minutes")
4. Users should receive notifications when alerts fire (email, Slack, PagerDuty)

**Below the line (out of scope):**

- Log aggregation and full-text search (separate concern)
- Distributed tracing (spans, traces)
- Anomaly detection via ML

What are the non-functional requirements?

Try it yourself first

We recommend you to practice the question yourself first to get instant personalized feedback as you go.

#### Non-Functional Requirements

Metrics monitoring systems can range from a single team's services to a fleet of hundreds of thousands of servers. Getting a sense of the scale of the system is important because it will influence a bunch of the decisions we need to make.

We might ask our interviewer or they might tell us "we need to design for monitoring 500k servers". That's a big fleet. If each server emits 100 metric data points every 10 seconds, that's **5 million metrics per second** at peak. Each data point is small (timestamp, value, labels) at roughly 100-200 bytes, but at that volume we're looking at **1GB per second** of raw ingestion. That's the crux of the problem.

**Core Requirements**

1. The system should scale to ingest 5M metrics per second from 500k servers
2. Dashboard queries should return within seconds, even for queries spanning days or weeks
3. Alerts should evaluate with low latency (< 1 minute from metric emission to alert firing)
4. The system should be highly available. We can tolerate eventual consistency for dashboards, but alert evaluation should be reliable.
5. The system should handle late or out-of-order data gracefully (network delays are common)

**Below the line (out of scope):**

- Multi-region replication (would add complexity)
- Strong consistency guarantees

Here's how your requirements section might look on your whiteboard:

The requirement for alerts to fire in under a minute might seem slow to some readers. "Wouldn't we want to fire *as soon as the event happens*?" Yes and no. In most production systems, it's difficult to see an event until you've accumulated enough data. Oftentimes alerts are (sensibly) set on moving averages or trends over time.

When you do want to fire an alert as soon as possible, it often is constructed in a very particular way. Amazon detects order drops (their most important event!) by looking for breaches of the number of milliseconds since their last order. Since they have so many orders, this number is very stable and allows them to fire almost instantaneously when something happens.

Designing metrics like this is an art, but rarely the focus for an interview like this! While there may be interviewers who are insistent and want to build a streaming event system, that's not where we'll focus here.
