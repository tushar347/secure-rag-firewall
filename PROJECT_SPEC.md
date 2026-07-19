# Secure RAG Firewall

## A Prompt-Injection-Resistant Multimodal AI Fact-Checking Platform for Bangladesh

This document defines the software architecture for an IEEE publication-quality research prototype that combines retrieval-augmented generation, multimodal evidence analysis, OCR-based document understanding, and adversarial prompt-injection defense for fact-checking workflows in Bangladesh.

---

## 1. Folder Structure

```text
secure-rag-firewall/
├── app/
│   ├── (marketing)/
│   ├── (auth)/
│   ├── dashboard/
│   ├── ingest/
│   ├── verify/
│   ├── evidence/
│   ├── admin/
│   └── api/
├── components/
│   ├── ui/
│   ├── layout/
│   ├── evidence/
│   ├── ingestion/
│   ├── security/
│   └── analytics/
├── lib/
│   ├── ai/
│   ├── ocr/
│   ├── rag/
│   ├── security/
│   ├── db/
│   ├── auth/
│   ├── validators/
│   └── utils/
├── public/
│   ├── assets/
│   ├── samples/
│   └── models/
├── prisma/
│   └── schema.prisma
├── docs/
│   ├── architecture/
│   ├── research/
│   └── eval/
├── tests/
│   ├── unit/
│   ├── integration/
│   └── e2e/
├── scripts/
├── config/
├── README.md
└── PROJECT_SPEC.md
```

---

## 2. Technology Stack

| Layer | Technology | Rationale |
|---|---|---|
| Frontend | Next.js 14+, React 18+, TypeScript | Fast app shell, SSR compatibility, strong ecosystem |
| UI Design | Tailwind CSS, shadcn/ui, Radix UI | Modern, accessible, reusable interface primitives |
| API Layer | Next.js Route Handlers + REST/JSON | Unified frontend/backend deployment and consistent auth patterns |
| Backend Services | Python microservices for OCR, embedding, and reasoning | Best fit for NLP, vision, and local model orchestration |
| Database | PostgreSQL + pgvector | Structured metadata, document storage, vector similarity |
| Cache | Redis | Session caching, rank caching, rate-limit state |
| Ingestion | Tesseract, EasyOCR, OCRmyPDF, OpenCV | Robust multimodal OCR workflows for Bengali and English |
| AI Models | Local LLMs, sentence-transformers, multilingual embeddings | Privacy-preserving local inference and low-latency deployment |
| Security | Keycloak or Auth.js, RBAC, WAF-ready middleware, encryption-at-rest | Security-first control plane for research deployment |
| DevOps | Docker, GitHub Actions, Postgres container, optional Kubernetes | Reproducible deployment and evaluation environments |
| Observability | OpenTelemetry, structured logging, Prometheus/Grafana | Research traceability and auditability |

---

## 3. Software Architecture

### High-Level Architecture

```mermaid
flowchart LR
    U[User] --> FE[Next.js Frontend]
    FE --> API[API Gateway / Route Handlers]
    API --> AUTH[Authentication & RBAC]
    API --> ING[Document Ingestion Service]
    API --> RAG[Retrieval & Evidence Engine]
    API --> VERIFY[Fact-Checking Orchestrator]
    ING --> OCR[OCR & Vision Pipeline]
    ING --> DB[(PostgreSQL + pgvector)]
    RAG --> EMB[Embedding Service]
    VERIFY --> LLM[Local LLM Reasoning Engine]
    VERIFY --> GUARD[Prompt-Injection & Jailbreak Guard]
    VERIFY --> AUDIT[Audit & Provenance Layer]
    DB --> CACHE[(Redis)]
    AUDIT --> LOG[Audit Logs / Evaluation Store]
```

### Architectural Principles

1. Security by design: every input, retrieval step, and model response is validated and logged.
2. Evidence-first reasoning: claims must be traceable to source documents or OCR-extracted evidence.
3. Local-first inference: the system prioritizes local models to reduce third-party data exposure.
4. Multimodal grounding: text, image, and document page evidence are all first-class inputs.
5. Reproducible research: every pipeline stage must be auditable, versioned, and benchmarkable.

### Runtime Components

- Frontend shell: dashboard, ingestion workspace, evidence explorer, admin console.
- API layer: authentication, ingestion orchestration, retrieval requests, fact-check submission.
- Ingestion engine: document parsing, OCR extraction, entity normalization, embedding generation.
- Reasoning engine: claim extraction, evidence ranking, contradiction detection, rubric-based scoring.
- Security layer: prompt-injection detection, output guard, provenance enforcement, rate limiting.
- Storage layer: relational DB for metadata and vector DB extension for semantic retrieval.

---

## 4. AI Pipeline

### 4.1 Input Processing

1. User uploads a document, image, or webpage snapshot.
2. The system classifies source type: PDF, image, scanned document, social media screenshot, or text snippet.
3. Metadata such as language, date, provenance, and author is extracted or normalized.
4. The input is assigned a content integrity fingerprint for later audit and tamper detection.

### 4.2 Claim Extraction

1. The system uses a local language model to extract atomic claims from the uploaded content.
2. Claims are normalized into structured units containing subject, predicate, object, confidence, and temporal references.
3. The claim generator produces multiple candidate representations for later evidence scoring.

### 4.3 Retrieval-Augmented Evidence Selection

1. A multilingual embedding model converts claims and evidence chunks into dense vectors.
2. Retrieval uses a hybrid approach: lexical matching + semantic similarity + source recency weighting.
3. Evidence candidates are filtered by provenance trust level and policy constraints.
4. Retrieved evidence is ranked by relevance, recency, and contradiction risk.

### 4.4 Prompt-Injection Resistance

1. A prompt-injection detector analyzes any user-supplied instructions or embedded markup before they are sent to the reasoning module.
2. The system enforces a policy hierarchy: system instructions > user instructions > document content.
3. Any conflicting or adversarial instruction is isolated and flagged as untrusted input.
4. The model is constrained to answer only from grounded evidence and cite retrieved sources.

### 4.5 Fact-Checking & Explanation Generation

1. The reasoning engine evaluates each claim against retrieved evidence.
2. Output is structured as: verdict, confidence, evidence snippets, contradiction notes, and source references.
3. Explanations are generated using citation-aware templates for publication clarity and reproducibility.
4. The pipeline produces a final JSON report for UI rendering and downstream evaluation.

---

## 5. OCR Pipeline

### 5.1 Document Intake

- Accepts PDF, image, scanned page, screenshot, and document bundles.
- Supports Bengali and English text extraction, including mixed-script content.
- Normalizes page orientation, contrast, and skew before OCR execution.

### 5.2 Preprocessing

1. Image enhancement: denoise, binarize, deskew, contrast normalization.
2. Page segmentation: detect blocks, tables, columns, handwritten notes, and forms.
3. Layout analysis: preserve reading order and table structure.
4. Language detection: determine whether OCR should be routed to Bengali, English, or mixed-language recognition.

### 5.3 OCR Execution

- Tesseract and EasyOCR are used as baseline OCR engines for text extraction.
- A confidence score is attached to each extracted block.
- OCR errors are flagged when confidence is low or when semantic consistency with neighboring content fails.

### 5.4 Post-OCR Structuring

1. Text is assembled into page-level and document-level representations.
2. OCR text is aligned to layout and stored with page coordinates.
3. Extracted entities such as dates, names, monetary amounts, and organizations are tagged.
4. The OCR output is passed to the RAG pipeline as evidence content and to the fact-checking module as structured provenance.

### 5.5 OCR Quality Control

- Confidence-based rejection for low-quality pages.
- Human-in-the-loop review flags for uncertain or multilingual pages.
- OCR provenance is preserved for later evaluation of factual drift or misrecognition.

---

## 6. Database Schema

### Core Tables

| Table | Purpose | Key Fields |
|---|---|---|
| users | User accounts and roles | id, email, password_hash, role, created_at |
| sessions | User sessions and authentication state | id, user_id, token_hash, expires_at |
| documents | Uploaded source files and metadata | id, title, source_type, checksum, language, created_at |
| document_pages | OCR page-level representation | id, document_id, page_number, image_path, ocr_text, confidence_score |
| claims | Extracted atomic claims | id, document_id, claim_text, claim_type, confidence, created_at |
| evidence_chunks | Retrieved chunks for grounding | id, document_id, chunk_text, embedding_vector, source_span, metadata |
| fact_checks | Final claim verdicts | id, claim_id, verdict, confidence_score, explanation, evidence_count |
| evidence_links | Mapping from claims to source evidence | id, fact_check_id, evidence_chunk_id, relevance_score |
| audit_logs | Security and pipeline events | id, actor_id, action, object_type, object_id, ip_hash, created_at |
| model_runs | Model execution traceability | id, run_type, model_name, input_hash, output_hash, latency_ms, status |
| policies | Security and retrieval policies | id, policy_name, active_flag, config_json |

### Vector Storage

- PostgreSQL with pgvector extension stores embeddings for semantic retrieval.
- Metadata indexes are created on language, source type, document date, and policy group.
- A hybrid retrieval index combines lexical and vector search for robustness.

---

## 7. API Endpoints

### Authentication

- POST /api/v1/auth/login — authenticate a user.
- POST /api/v1/auth/logout — terminate a session.
- GET /api/v1/auth/me — retrieve current user context.

### Ingestion

- POST /api/v1/uploads — upload document or image assets.
- POST /api/v1/ingest — start OCR + normalization pipeline.
- GET /api/v1/ingest/{job_id} — fetch ingestion status and logs.
- GET /api/v1/documents/{document_id} — retrieve document metadata.

### Verification

- POST /api/v1/verify — run fact-check workflow on a claim or document.
- GET /api/v1/verify/{job_id} — fetchresult and evidence set.
- POST /api/v1/claims/extract — extract claims from raw content.
- POST /api/v1/evidence/search — search grounded evidence by query.

### Administration

- GET /api/v1/admin/models — list active model configuration.
- POST /api/v1/admin/policies — update security or retrieval policy.
- GET /api/v1/admin/audit — retrieve audit log events.
- GET /api/v1/admin/metrics — fetch system performance and evaluation metrics.

### External Integration

- POST /api/v1/webhooks/ingest — callback from ingestion workers.
- POST /api/v1/webhooks/verify — callback for asynchronous verification jobs.

---

## 8. Frontend Pages

1. Home / Landing Page
   - Overview of the platform, research motivation, and demo capabilities.

2. Upload Workspace
   - Drag-and-drop ingestion for PDFs, screenshots, and scanned documents.

3. Verification Dashboard
   - Claim list, verdict cards, evidence view, and confidence visualizations.

4. Evidence Explorer
   - Source document viewer, OCR text overlay, citation timeline, and provenance metadata.

5. Admin Console
   - Model configuration, policy management, audit logs, and evaluation status.

6. Research Evaluation Page
   - Benchmark results, adversarial test cases, and performance scorecards.

---

## 9. Reusable Components

- FileDropzone — document upload experience with multi-format validation.
- DocumentPreview — display document pages, thumbnails, and OCR overlays.
- EvidenceCard — show a grounded evidence snippet with citation metadata.
- ClaimChip — represent extracted claims and their status.
- VerdictBadge — display label for true, false, mixed, or inconclusive verdicts.
- PromptInjectionAlert — visibly warn users when unsafe instruction patterns are detected.
- CitationTimeline — show source ordering and evidence provenance.
- AuditTrail — display secure event history for compliance and research reproducibility.
- AnalyticsPanel — summarize results, confidence, and model latency.
- PolicyConfigPanel — configure retrieval and security rules without code changes.

---

## 10. Security Modules

### Input Security

- Content sanitization for uploaded files and free-text prompts.
- MIME and file-type verification before processing.
- Sandbox execution for untrusted document parsing and OCR services.

### Prompt-Injection Defense

- Instruction hierarchy enforcement.
- Prompt wrapping and trusted-context isolation.
- Adversarial example detection before reasoning execution.
- Response guardrails that prohibit ungrounded claims.

### Access Control

- RBAC for researchers, reviewers, and administrators.
- Session-based authentication with secure token handling.
- API rate limiting and anomaly detection for suspicious traffic.

### Data Protection

- Encryption at rest for stored documents and logs.
- Encryption in transit for all API communications.
- Provenance tracking for every evidence artifact and evaluation result.
- Audit logging for compliance, forensic review, and publication reproducibility.

---

## 11. Local AI Models

### Recommended Local Model Stack

| Purpose | Model Family | Notes |
|---|---|---|
| Reasoning | Llama 3.1 8B Instruct (Q4 / Q5 quantized) | Strong instruction following and explanation quality |
| Embeddings | bge-m3 or E5 multilingual | Strong multilingual retrieval support |
| Bengali Understanding | MuRIL-based or LaBSE-compatible embeddings | Useful for Bangla retrieval and semantic matching |
| OCR | Tesseract + EasyOCR | Baseline OCR for scanned documents and screenshots |
| Vision-Language | Phi-3.5 Vision or Idefics2 | Optional multimodal reading from screenshots and forms |
| Prompt-Injection Detection | DeBERTa-v3 or multilingual BERT classifier | Flags adversarial instructions and unsafe prompt patterns |
| Speech (Optional) | Whisper medium | For audio or spoken evidence ingestion |

### Model Deployment Strategy

- Models run locally wherever possible to preserve privacy and research reproducibility.
- A fallback routing layer can direct requests to cloud services only when local availability is insufficient.
- All model outputs are versioned, hashed, and logged for evaluation.

---

## 12. Development Roadmap

### Phase 0 — Foundation

- Define architecture, storage model, and branch policy.
- Set up project skeleton, CI pipeline, and deployment environment.

### Phase 1 — Ingestion & UI

- Document upload support.
- OCR pipeline integration and page preview.
- Basic dashboard and evidence explorer.

### Phase 2 — Retrieval & Fact-Checking

- Embedding pipeline and hybrid retrieval.
- Claim extraction and evidence ranking.
- Verdict rendering with explanation support.

### Phase 3 — Security Hardening

- Prompt-injection detection.
- Policy enforcement and audit logging.
- Access control and rate limiting.

### Phase 4 — Evaluation & Publication Readiness

- Benchmarking against adversarial datasets.
- Comparative evaluation of OCR accuracy and evidence grounding.
- Final packaging, documentation, and reproducibility artifacts.

---

## 13. Git Branch Strategy

### Branch Model

- main — production-stable branch for reviewed and release-ready work.
- develop — integration branch for ongoing features and research experiments.
- feature/<short-name> — isolated work for new capabilities or UI modules.
- fix/<issue-id>-<short-name> — bug-fix branch for defects and regressions.
- hotfix/<issue-id> — urgent fixes to the latest stable release.
- release/<version> — release preparation branch for publication or demo milestones.

### Workflow Rules

1. All changes merge into develop through pull requests.
2. main receives merges only from develop after validation and review.
3. Feature branches must be short-lived and rebased regularly.
4. Every merge requires at least one reviewer and automated validation.
5. Security-sensitive changes require additional review from the architecture or security owner.

---

## Architectural Summary

The Secure RAG Firewall architecture is designed as a layered, security-first platform for evidence-grounded fact-checking. It combines a Next.js-based frontend, a structured API layer, OCR and retrieval services, local AI inference, and a policy-driven security control plane. The system is optimized for multimodal evidence analysis, research transparency, and prompt-injection resistance in a Bangladesh-focused fact-checking context.
