import json
import math
import os
import re
import urllib.request
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Tuple

try:
    from pypdf import PdfReader
except ImportError:
    PdfReader = None

STOPWORDS = {
    "a", "an", "the", "is", "are", "was", "were", "am", "be", "been", "being",
    "in", "on", "at", "to", "for", "of", "with", "by", "from", "and", "or",
    "but", "not", "this", "that", "it", "its", "as", "do", "does", "did",
    "can", "could", "will", "would", "should", "have", "has", "had", "i",
    "you", "your", "my", "me", "we", "our", "they", "their", "what", "which",
    "who", "how", "when", "where", "why", "about", "tell", "give", "please",
    "know", "want", "show", "explain", "describe",
}

SYNONYMS = {
    "stack": ["skill", "technical", "language", "backend", "cloud", "framework"],
    "tech": ["skill", "technical", "language", "backend", "cloud", "framework"],
    "technology": ["skill", "technical", "language", "backend", "cloud"],
    "technologies": ["skill", "technical", "language", "backend", "cloud"],
    "skills": ["skill", "technical", "language", "backend", "cloud"],
    "projects": ["project", "aegisops", "sentinelauth"],
    "project": ["project", "aegisops", "sentinelauth"],
    "experience": ["experience", "contributor", "learning", "unlimited", "equality"],
    "work": ["experience", "contributor", "project", "internship", "freelancing"],
    "opensource": ["open", "source", "contributor", "learning"],
    "internship": ["internship", "freelancing", "open", "introduction", "contact"],
    "intern": ["internship", "freelancing", "open", "introduction", "contact"],
    "freelance": ["freelancing", "internship", "open", "introduction", "contact"],
    "freelancing": ["freelancing", "internship", "open", "introduction", "contact"],
    "hire": ["internship", "freelancing", "open", "contact", "email"],
    "available": ["open", "internship", "freelancing"],
    "college": ["education", "smvdu", "university", "btech", "cgpa"],
    "university": ["education", "smvdu", "btech", "cgpa"],
    "degree": ["education", "smvdu", "btech", "cgpa"],
    "dsa": ["honor", "leetcode", "atcoder", "codechef", "problem"],
    "coding": ["honor", "leetcode", "atcoder", "codechef", "problem"],
    "achievements": ["honor", "award", "certification", "hackathon"],
    "certificates": ["certification", "honor", "coursera", "aws"],
    "reach": ["contact", "email", "github", "linkedin", "mobile"],
}


@dataclass
class DocumentChunk:
    source: str
    section: str
    text: str
    tokens: List[str]


def _stem(word: str) -> str:
    if len(word) > 4 and word.endswith("ies"):
        return word[:-3] + "y"
    if len(word) > 4 and word.endswith("s") and not word.endswith("ss"):
        return word[:-1]
    return word


def _tokenize(text: str, expand_synonyms: bool = False) -> List[str]:
    words = re.findall(r"[a-z0-9\+\#]+", text.lower())
    tokens: List[str] = []
    for w in words:
        if w in STOPWORDS or len(w) <= 1:
            continue
        stemmed = _stem(w)
        tokens.append(stemmed)
        if expand_synonyms and w in SYNONYMS:
            tokens.extend(_stem(s) for s in SYNONYMS[w])
    return tokens


def _split_markdown_sections(content: str, source_name: str) -> List[DocumentChunk]:
    chunks: List[DocumentChunk] = []
    current_section = "Overview"
    parent_section = ""
    buffer: List[str] = []

    def flush():
        text = "\n".join(buffer).strip()
        if text:
            label = f"{parent_section} — {current_section}" if parent_section and parent_section != current_section else current_section
            paragraphs = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
            for para in paragraphs:
                tokens = _tokenize(f"{label} {para}", expand_synonyms=False)
                if tokens:
                    chunks.append(
                        DocumentChunk(
                            source=source_name,
                            section=current_section,
                            text=para,
                            tokens=tokens,
                        )
                    )

    for line in content.splitlines():
        h2 = re.match(r"^##\s+(.+)$", line.strip())
        h3 = re.match(r"^###\s+(.+)$", line.strip())
        h1 = re.match(r"^#\s+(.+)$", line.strip())
        if h1:
            flush()
            buffer.clear()
            parent_section = ""
            current_section = h1.group(1).strip()
        elif h2:
            flush()
            buffer.clear()
            parent_section = h2.group(1).strip()
            current_section = parent_section
        elif h3:
            flush()
            buffer.clear()
            current_section = h3.group(1).strip()
        else:
            buffer.append(line)

    flush()
    return chunks


def _extract_pdf_text(path: Path) -> str:
    if PdfReader is None:
        return ""
    reader = PdfReader(str(path))
    pages = [page.extract_text() or "" for page in reader.pages]
    return "\n\n".join(pages)


def _clean_text(text: str) -> str:
    # Convert markdown bullets to clean bullet points while keeping **bold** for UI rendering
    lines = []
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("- "):
            lines.append("• " + stripped[2:])
        else:
            lines.append(stripped)
    return "\n".join(lines)


class PortfolioRAG:
    """Pure-Python BM25 Document Q&A / RAG engine with smart intent routing."""

    def __init__(self, knowledge_dir: Path):
        self.knowledge_dir = knowledge_dir
        self.chunks: List[DocumentChunk] = []
        self.doc_freqs: Dict[str, int] = {}
        self.avg_dl: float = 1.0
        self.loaded_files: List[str] = []
        self.reload()

    def reload(self) -> None:
        self.chunks = []
        self.loaded_files = []
        if not self.knowledge_dir.exists():
            self.knowledge_dir.mkdir(parents=True, exist_ok=True)

        for path in sorted(self.knowledge_dir.iterdir()):
            if not path.is_file():
                continue
            ext = path.suffix.lower()
            content = ""
            if ext in {".md", ".txt"}:
                content = path.read_text(encoding="utf-8", errors="ignore")
            elif ext == ".pdf":
                content = _extract_pdf_text(path)
            else:
                continue

            if content.strip():
                self.loaded_files.append(path.name)
                self.chunks.extend(_split_markdown_sections(content, path.name))

        df: Counter = Counter()
        total_len = 0
        for chunk in self.chunks:
            total_len += len(chunk.tokens)
            for term in set(chunk.tokens):
                df[term] += 1

        self.doc_freqs = dict(df)
        self.avg_dl = (total_len / len(self.chunks)) if self.chunks else 1.0

    def _find_by_section(self, *keywords: str) -> List[DocumentChunk]:
        matches = []
        for chunk in self.chunks:
            sec = chunk.section.lower()
            if any(kw in sec for kw in keywords):
                matches.append(chunk)
        return matches

    def retrieve(self, query: str, top_k: int = 3) -> List[Tuple[DocumentChunk, float]]:
        if not self.chunks:
            return []

        q_tokens = _tokenize(query, expand_synonyms=True)
        if not q_tokens:
            return [(c, 0.0) for c in self.chunks[:top_k]]

        n_docs = len(self.chunks)
        k1 = 1.5
        b = 0.75
        scored: List[Tuple[DocumentChunk, float]] = []

        for chunk in self.chunks:
            tf_counts = Counter(chunk.tokens)
            dl = len(chunk.tokens)
            score = 0.0

            for term in q_tokens:
                if term not in tf_counts:
                    continue
                df = self.doc_freqs.get(term, 0)
                idf = math.log((n_docs - df + 0.5) / (df + 0.5) + 1.0)
                tf = tf_counts[term]
                denom = tf + k1 * (1.0 - b + b * (dl / self.avg_dl))
                score += idf * ((tf * (k1 + 1.0)) / denom)

            section_tokens = set(_tokenize(chunk.section, expand_synonyms=False))
            for term in q_tokens:
                if term in section_tokens:
                    score += 1.5

            if score > 0:
                scored.append((chunk, score))

        scored.sort(key=lambda x: x[1], reverse=True)
        return scored[:top_k]

    def _call_llm(
        self, query: str, contexts: List[DocumentChunk], history: Optional[List[dict]] = None
    ) -> Optional[str]:
        context_text = "\n\n".join(
            f"[{c.source} — {c.section}]\n{c.text}" for c in contexts
        )
        system_prompt = (
            "You are the portfolio AI assistant for Rohit Raj, a Backend & Agentic AI Engineer. "
            "Answer the visitor's question using ONLY the provided resume/portfolio context below. "
            "Be concise (2-4 sentences), friendly, and accurate. If the context does not contain "
            "the answer, invite the visitor to use the Contact form or email rohit.raj.code@gmail.com.\n\n"
            f"CONTEXT:\n{context_text}"
        )

        openai_key = os.getenv("OPENAI_API_KEY", "").strip()
        if openai_key:
            messages = [{"role": "system", "content": system_prompt}]
            for turn in (history or [])[-6:]:
                role = "user" if turn.get("sender") == "user" else "assistant"
                messages.append({"role": role, "content": turn.get("text", "")})
            messages.append({"role": "user", "content": query})

            payload = json.dumps(
                {
                    "model": os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
                    "messages": messages,
                    "max_tokens": 250,
                    "temperature": 0.4,
                }
            ).encode("utf-8")

            req = urllib.request.Request(
                "https://api.openai.com/v1/chat/completions",
                data=payload,
                headers={
                    "Content-Type": "application/json",
                    "Authorization": f"Bearer {openai_key}",
                },
                method="POST",
            )
            try:
                with urllib.request.urlopen(req, timeout=12) as resp:
                    data = json.loads(resp.read().decode("utf-8"))
                    return data["choices"][0]["message"]["content"].strip()
            except Exception:
                pass

        gemini_key = os.getenv("GEMINI_API_KEY", "").strip()
        if gemini_key:
            model = os.getenv("GEMINI_MODEL", "gemini-2.0-flash")
            url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={gemini_key}"
            payload = json.dumps(
                {
                    "contents": [
                        {
                            "role": "user",
                            "parts": [{"text": f"{system_prompt}\n\nVISITOR QUESTION: {query}"}],
                        }
                    ]
                }
            ).encode("utf-8")
            req = urllib.request.Request(
                url,
                data=payload,
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            try:
                with urllib.request.urlopen(req, timeout=12) as resp:
                    data = json.loads(resp.read().decode("utf-8"))
                    return data["candidates"][0]["content"]["parts"][0]["text"].strip()
            except Exception:
                pass

        return None

    def _rule_grounded_answer(self, query: str) -> Optional[Tuple[str, List[str]]]:
        q = query.lower().strip()

        # Greeting / Intro
        if re.fullmatch(r"(hi|hello|hey|hii|yo|namaste)[!.\s]*", q) or any(
            p in q for p in ["who are you", "about yourself", "introduce", "your intro", "who is rohit"]
        ):
            return (
                "Hi! I'm **Rohit Raj**, a **Backend & Agentic AI Engineer** from India. "
                "I specialize in building scalable Python APIs (FastAPI, Flask, Django), autonomous AI orchestration workflows, and cloud-native systems on AWS, Docker, and Kubernetes.\n\n"
                "I'm currently **open for Internships & Freelancing**—feel free to ask about my projects (**AegisOps**, **SentinelAuth**), tech stack, or open-source work!",
                ["Tell me about AegisOps", "Tell me about SentinelAuth", "What is your tech stack?", "Are you open for internships?"],
            )

        # Availability: Internship & Freelancing
        if any(w in q for w in ["internship", "intern", "freelanc", "hire", "available", "opportunity", "job"]):
            return (
                "Yes! Rohit is currently **open for Internships & Freelancing** in Backend Engineering, Cloud Architecture, and Agentic AI.\n\n"
                "You can reach him at **rohit.raj.code@gmail.com**, connect on LinkedIn, or send a message using the Contact form below.",
                ["What is your tech stack?", "Tell me about AegisOps", "Tell me about your experience"],
            )

        # Tech stack / Skills
        if any(w in q for w in ["stack", "skill", "technolog", "tech ", "languages", "tools"]):
            return (
                "Rohit's core stack centers on **Backend, Cloud & Agentic AI**:\n\n"
                "• **Languages & Core:** Python, C++, Go, SQL, Data Structures & Algorithms, System Design, TDD\n"
                "• **Backend & APIs:** FastAPI, Flask, Django, Asyncio, REST APIs, Microservices\n"
                "• **Agentic AI & ML:** AI Orchestration, Tool Calling (Amazon Bedrock), PyTorch, Scikit-learn, ONNX Runtime\n"
                "• **Cloud, Security & DevOps:** AWS (Bedrock, SQS, DynamoDB, S3, CloudWatch, EC2, IAM), Docker, Kubernetes, PostgreSQL, Redis, GitHub Actions, Pytest, Locust",
                ["Tell me about AegisOps", "Tell me about SentinelAuth", "Tell me about your experience"],
            )

        # Specific Project: AegisOps
        if "aegis" in q:
            return (
                "**AegisOps** is a distributed AWS incident triage & self-healing agent Rohit built in 2026 using **Python, FastAPI, Asyncio, AWS (SQS, DynamoDB, S3, Bedrock, IAM, CloudWatch), and Docker**.\n\n"
                "It uses SQS (with DLQ redrive) + DynamoDB idempotency keys for exactly-once event processing, runs a stateful **Plan -> Inspect -> Verify -> Act** agentic loop via Amazon Bedrock Converse API with least-privilege tools, and enforces reliability with thread-safe circuit breakers, S3 quarantine, human-in-the-loop (HITL) gates, and p50/p95/p99 `/metrics`.",
                ["Tell me about SentinelAuth", "What is your tech stack?", "How can I contact you?"],
            )

        # Specific Project: SentinelAuth
        if "sentinel" in q:
            return (
                "**SentinelAuth** is a real-time auth & anomaly detection microservice built with **Python, FastAPI, Asyncio, Redis, PostgreSQL, Scikit-learn (ONNX), and Docker**.\n\n"
                "It verifies ECDSA/JWT-signed payloads behind an atomic **Redis Lua sliding-window rate limiter** with zero raw PII storage (**HMAC-SHA256**), and runs an Isolation Forest ONNX model on real-time behavioral features (velocity, failure ratio, geo-jump, device mismatch) at **<20ms CPU inference**.",
                ["Tell me about AegisOps", "What is your tech stack?", "How can I contact you?"],
            )

        # General Projects
        if "project" in q:
            return (
                "Rohit has built two flagship Backend & Agentic AI systems:\n\n"
                "• **AegisOps** — Distributed AWS incident triage & self-healing agent using FastAPI, SQS, DynamoDB, Amazon Bedrock tool calling, circuit breakers, and HITL gates.\n"
                "• **SentinelAuth** — Async FastAPI auth & anomaly detection microservice with a Redis Lua rate limiter, zero-PII HMAC-SHA256 logging, and <20ms ONNX inference.\n\n"
                "Ask me about either project for the full architecture breakdown!",
                ["Tell me about AegisOps", "Tell me about SentinelAuth", "Tell me about your experience"],
            )

        # Experience / Open Source
        if any(w in q for w in ["experience", "open source", "open-source", "learning unlimited", "learning equality"]):
            return (
                "Rohit contributes part-time to two open-source organizations:\n\n"
                "• **Learning Unlimited (Jan 2026 – Present):** Streamlined a Python/Django budget workflow processing **500+ monthly approvals** (20% less admin overhead) and refactored 16+ microservice files using state-locking.\n"
                "• **Learning Equality (Nov 2025 – Present):** Collaborated in Agile sprints to maintain stability for **6M+ offline-first learners**, mentor contributors, and migrate test suites using strict TDD (**80%+ coverage**).",
                ["Tell me about AegisOps", "What is your tech stack?", "Are you open for internships?"],
            )

        # Education
        if any(w in q for w in ["education", "college", "university", "smvdu", "cgpa", "btech", "b.tech"]):
            return (
                "Rohit is pursuing a **B.Tech in Electronics and Communication Engineering** at **Shri Mata Vaishno Devi University (SMVDU)**, Katra, J&K (2024–2028, CGPA: **7.40/10** till 4th Sem), with coursework in DSA, OOP, Operating Systems, DBMS, and Computer Networks.",
                ["What is your tech stack?", "Tell me about your projects"],
            )

        # Honors / DSA / Certifications
        if any(w in q for w in ["dsa", "leetcode", "atcoder", "codechef", "hackathon", "award", "honor", "certif"]):
            return (
                "Rohit has solved **500+ DSA problems** across LeetCode (`pandeyrohitt`), AtCoder (`rohitraj1`), and CodeChef (`rohitt_pandey`), qualified for the **HackerEarth Big Code Qualifier Round (2026)**, competed in the **Gen AI Exchange Hackathon (2025)**, and holds an **AWS/Coursera Generative AI Models** certification.",
                ["Tell me about AegisOps", "Tell me about your experience"],
            )

        # Contact
        if any(w in q for w in ["contact", "email", "phone", "mobile", "github", "linkedin", "reach"]):
            return (
                "You can reach Rohit directly at **rohit.raj.code@gmail.com**, explore his code on **GitHub** (github.com/rohitt-pandey), or connect on **LinkedIn** (linkedin.com/in/rohitt-raj).\n\n"
                "You can also drop a message anytime using the **Contact form** at the bottom of the page!",
                ["Are you open for internships?", "Tell me about your projects"],
            )

        return None

    def answer(
        self, query: str, history: Optional[List[dict]] = None
    ) -> Tuple[str, List[str]]:
        results = self.retrieve(query, top_k=3)
        top_chunks = [chunk for chunk, _ in results]

        # If LLM key is configured, use full RAG + LLM generation
        if top_chunks:
            llm_text = self._call_llm(query, top_chunks, history)
            if llm_text:
                return (
                    llm_text,
                    [
                        "Tell me about AegisOps",
                        "Tell me about SentinelAuth",
                        "What is your tech stack?",
                        "Are you open for internships?",
                    ],
                )

        # Smart section-grounded response for common portfolio questions
        grounded = self._rule_grounded_answer(query)
        if grounded is not None:
            return grounded

        if not results:
            return (
                "I'm Rohit's portfolio assistant! Ask me about his background, AegisOps, SentinelAuth, open-source experience, tech stack, or internship/freelancing availability.",
                [
                    "Tell me about AegisOps",
                    "Tell me about SentinelAuth",
                    "What is your tech stack?",
                    "Are you open for internships?",
                ],
            )

        best = top_chunks[0]
        reply_parts = [f"**{best.section}**\n{_clean_text(best.text)}"]
        if len(top_chunks) > 1 and results[1][1] > results[0][1] * 0.7:
            second = top_chunks[1]
            reply_parts.append(f"**{second.section}**\n{_clean_text(second.text)}")

        return (
            "\n\n".join(reply_parts),
            [
                "Tell me about AegisOps",
                "Tell me about SentinelAuth",
                "What is your tech stack?",
                "Are you open for internships?",
            ],
        )
