# Rohit Raj — Backend & Agentic AI Engineer

## Introduction
Hi! I'm **Rohit Raj**, a **Backend & Agentic AI Engineer** with experience building scalable APIs, autonomous AI workflows, AI orchestration pipelines, and cloud-native systems using Python, FastAPI, Flask, Docker, AWS, and Kubernetes. I am focused on clean architecture, security, and production reliability.
I am currently **open for Internships and Freelancing** opportunities in Backend, Cloud, and Agentic AI Engineering.

## Education
- **Shri Mata Vaishno Devi University (SMVDU)**, Katra, J&K
- **B.Tech in Electronics and Communication Engineering** (CGPA: 7.40/10 till 4th Sem) | July 2024 – Expected June 2028
- **Relevant Coursework:** Data Structures & Algorithms, Object-Oriented Programming (OOP), Operating Systems, DBMS, Computer Networks

## Experience
### Learning Unlimited — Open-Source Contributor (Part-Time, Remote | January 2026 – Present)
- Engineered and streamlined a **Python/Django** budget workflow with automated email triggers and REST API integrations, processing **500+ monthly approvals** and reducing administrative overhead by **20%**.
- Refactored **16+ core files** utilizing state-locking within a microservices architecture, enforcing data consistency and preventing invalid state transitions.

### Learning Equality — Open-Source Contributor (Part-Time, Remote | November 2025 – Present)
- Collaborated in Agile sprints to mentor junior contributors and ship core UI updates, maintaining stability for **6M+ learners** in offline-first environments.
- Migrated the PDF viewer test suite to Vue Testing Library adopting strict TDD, achieving **80%+ code coverage**.

## Projects
### AegisOps — Distributed AWS Incident Triage & Self-Healing Agent (2026)
- **Stack:** Python, FastAPI, Asyncio, AWS (SQS, DynamoDB, S3, Bedrock, IAM, CloudWatch), Docker, Pytest, Locust
- Architected an event-driven ingestion pipeline using **Amazon SQS** (with DLQ redrive) and **DynamoDB idempotency keys** to guarantee exactly-once processing under at-least-once delivery.
- Built a stateful **Agentic AI triage loop** (Plan -> Inspect -> Verify -> Act) via **Amazon Bedrock Converse API** with tool calling, least-privilege scoped tools, and a deterministic rule pre-filter to reduce LLM inference cost.
- Enforced AI safety and reliability controls via a thread-safe `CLOSED -> OPEN -> HALF_OPEN` **circuit breaker**, S3 quarantine archival, human-in-the-loop (HITL) approval gates, and a `/metrics` REST endpoint tracking p50/p95/p99 triage latency.

### SentinelAuth — Real-Time Auth & Anomaly Detection Microservice (2026)
- **Stack:** Python, FastAPI, Asyncio, Redis, PostgreSQL, Scikit-learn (ONNX), Docker, Locust
- Architected an async **FastAPI (Asyncio)** REST microservice verifying ECDSA/JWT-signed auth payloads with an atomic **Redis Lua sliding-window rate limiter** and zero raw PII storage (**HMAC-SHA256**).
- Engineered real-time behavioral features (request velocity, failure ratio, Haversine geo-jump, device mismatch) and deployed an **Isolation Forest ONNX model** achieving **<20ms CPU inference**.
- Implemented non-blocking audit logging in async PostgreSQL, structured JSON logging, and a `/metrics` observability endpoint tracking p50/p95/p99 latency; validated via Pytest and Locust load testing.

## Technical Skills
- **Languages & Core:** Python, C++, Go, JavaScript, SQL, Data Structures & Algorithms, OOP, System Design, TDD
- **Backend & APIs:** FastAPI, Flask, Django, Asyncio, REST APIs, Microservices, Node.js, Gin
- **Agentic AI & ML:** Agentic AI Workflows, AI Orchestration, Tool Calling (Amazon Bedrock), Scikit-learn, PyTorch, ONNX Runtime
- **Cloud & Security:** AWS (Bedrock, SQS, DynamoDB, S3, CloudWatch, EC2, IAM), Rate Limiting, Circuit Breakers, Idempotency, ECDSA/JWT, HMAC-SHA256, Least-Privilege Access Control
- **Databases & DevOps:** PostgreSQL, Redis, MongoDB, Docker, Kubernetes, Linux, Nginx, GitHub Actions (CI/CD), Pytest, Locust

## Honors, Awards & Certifications
- **500+ DSA Problems Solved** across LeetCode (`pandeyrohitt`), AtCoder (`rohitraj1`, 10 Kyu), and CodeChef (`rohitt_pandey`, Div 3).
- Qualified in the **HackerEarth Big Code Qualifier Round** (March 2026).
- Competed in the Professional Track at the **Gen AI Exchange Hackathon** (2025).
- **Certifications:** Generative AI Models (AWS / Coursera) | Web Development (Internshala).

## Contact
- **Email:** rohit.raj.code@gmail.com
- **GitHub:** https://github.com/rohitt-pandey
- **LinkedIn:** https://www.linkedin.com/in/rohitt-raj
