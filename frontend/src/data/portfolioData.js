export const PROFILE = {
  brand: 'ROHIT SPACE',
  name: 'Rohit Raj',
  location: 'India',
  availability: 'Open for Internships & Freelancing',
  headline: "Hii, I'm Rohit Raj",
  headlineLine2: 'Backend & Agentic AI Engineer',
  subtitle:
    'Backend & Agentic AI Engineer with experience building scalable APIs, autonomous AI workflows, RAG pipelines, LLM evals, AI orchestration, and cloud-native systems using Python, FastAPI, Flask, Docker, AWS, and Kubernetes. Focused on clean architecture and production reliability.',
  bio: 'Open for Internships & Freelancing in Backend, Cloud & Agentic AI Engineering. Connect with me via email, GitHub, or LinkedIn.',
  email: 'rohit.raj.code@gmail.com',
  githubUrl: 'https://github.com/rohitt-pandey',
  linkedinUrl: 'https://www.linkedin.com/in/rohitt-raj',
};

export const MARQUEE_COL_1 = [
  'Scalable APIs',
  'AI Orchestration',
  'RAG Pipelines',
  'FastAPI & Flask',
];

export const MARQUEE_COL_2 = [
  'Autonomous Agents',
  'LLM Evals',
  'Cloud-Native AWS',
  'Docker & Kubernetes',
];

export const SERVICES = [
  {
    id: 'agentic-ai',
    title: 'Autonomous AI & Orchestration',
    description:
      'Designing autonomous AI workflows, tool calling, and reliable multi-agent orchestration pipelines.',
  },
  {
    id: 'rag',
    title: 'RAG & Knowledge Systems',
    description:
      'Building retrieval-augmented generation (RAG) pipelines grounded in your private data and documents.',
  },
  {
    id: 'llm-evals',
    title: 'LLM Evals & Reliability',
    description:
      'Automated LLM evaluations, guardrails, structured outputs, and production reliability controls.',
  },
  {
    id: 'fastapi',
    title: 'Scalable Python APIs',
    description:
      'Clean, high-throughput REST APIs and backend microservices built with Python, FastAPI, and Flask.',
  },
  {
    id: 'cloud',
    title: 'Cloud-Native Systems (AWS)',
    description:
      'Architecting resilient, event-driven cloud-native backends on AWS focused on clean architecture.',
  },
  {
    id: 'devops',
    title: 'Docker, Kubernetes & CI/CD',
    description:
      'Containerized deployments, Kubernetes orchestration, automated testing, and production observability.',
  },
];

export const GALLERY_ITEMS = [
  {
    id: 'aegisops',
    title: 'AegisOps — AWS Incident Triage Agent',
    year: '2026',
    category: 'Agentic AI + AWS',
    highlight: 'Exactly-Once Processing + Circuit Breakers',
    architecture: 'SQS (DLQ) -> DynamoDB -> Bedrock Agent -> S3 / HITL',
    description:
      'Distributed self-healing incident triage agent with Plan -> Inspect -> Verify -> Act loop via Amazon Bedrock Converse API, least-privilege tools, and p50/p95/p99 /metrics.',
    tags: ['Python', 'FastAPI', 'AWS Bedrock', 'SQS', 'DynamoDB', 'Docker'],
    link: 'https://github.com/rohitt-pandey',
    image: '',
  },
  {
    id: 'sentinelauth',
    title: 'SentinelAuth — Real-Time Anomaly Microservice',
    year: '2026',
    category: 'Security + ONNX ML',
    highlight: '<20ms CPU ONNX Inference',
    architecture: 'FastAPI -> Redis Lua Limiter -> Isolation Forest ONNX -> Async PG',
    description:
      'Async auth & anomaly detection microservice verifying ECDSA/JWT payloads with atomic Redis Lua sliding-window rate limiting and zero raw PII storage (HMAC-SHA256).',
    tags: ['FastAPI', 'Asyncio', 'Redis Lua', 'PostgreSQL', 'ONNX', 'Locust'],
    link: 'https://github.com/rohitt-pandey',
    image: '',
  },
  {
    id: 'open-source',
    title: 'Open Source — Learning Unlimited & Learning Equality',
    year: '2025–2026',
    category: 'Open Source Backend & TDD',
    highlight: '6M+ Learners · 500+ Monthly Approvals',
    architecture: 'Python / Django State-Locking · Strict TDD (80%+ Coverage)',
    description:
      'Streamlined Python/Django budget workflows at Learning Unlimited (20% less overhead, 16+ files refactored with state-locking) and shipped core stability & TDD test migrations for 6M+ learners at Learning Equality.',
    tags: ['Python', 'Django', 'Microservices', 'TDD', 'Agile', 'CI/CD'],
    link: 'https://github.com/rohitt-pandey',
    image: '',
  },
];
