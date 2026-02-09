# BharatLaunch AI - System Architecture

## Visual Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                          BHARATLAUNCH AI ARCHITECTURE                            │
│                        Sovereign Startup Engine for India                        │
└─────────────────────────────────────────────────────────────────────────────────┘

┌──────────────────┐
│ Indian Developer │ (Voice Input: Hindi, Tamil, Telugu, Bengali)
└────────┬─────────┘
         │
         ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                              API LAYER                                           │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                        Amazon API Gateway                                │   │
│  │  • REST API Endpoints  • Request Validation  • Throttling               │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
└────────────────────────────────────┬────────────────────────────────────────────┘
                                     │
                                     ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                        LANGUAGE PROCESSING LAYER                                 │
│  ┌──────────────────────────┐         ┌──────────────────────────────┐         │
│  │  Voice Intake Lambda     │────────▶│   Bhashini API Integration   │         │
│  │  • Audio Buffer Receipt  │         │   • Transcription            │         │
│  │  • Quality Validation    │         │   • Translation to English   │         │
│  │  • 512MB / 30s timeout   │         │   • Retry Logic (3x)         │         │
│  └──────────────────────────┘         └──────────────────────────────┘         │
└────────────────────────────────────┬────────────────────────────────────────────┘
                                     │ Structured Requirements
                                     ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                      MULTI-AGENT ORCHESTRATION LAYER                             │
│  ┌──────────────────────────────────────────────────────────────────────────┐  │
│  │                    AWS Step Functions (State Machine)                     │  │
│  │  States: TRANSCRIPTION → REQUIREMENTS → DESIGN → COMPLIANCE → TASKS      │  │
│  └──────────────────────────────────────────────────────────────────────────┘  │
│                                     │                                            │
│         ┌───────────────────────────┼───────────────────────────┐               │
│         ▼                           ▼                           ▼               │
│  ┌─────────────┐            ┌─────────────┐           ┌─────────────┐          │
│  │  PM Agent   │            │  Architect  │           │ Compliance  │          │
│  │  (Bedrock)  │            │    Agent    │           │   Auditor   │          │
│  │             │            │  (Bedrock)  │           │  (Bedrock)  │          │
│  │ Generates:  │            │             │           │             │          │
│  │ requirements│            │ Generates:  │           │ Validates:  │          │
│  │    .md      │            │  design.md  │           │ • GST API   │          │
│  │             │            │  tasks.md   │           │ • UPI       │          │
│  │ Uses:       │            │             │           │ • DPDP Act  │          │
│  │ Claude 3.5  │            │ Uses:       │           │             │          │
│  │  Sonnet     │            │ Claude 3.5  │           │ Uses:       │          │
│  │             │            │  Sonnet     │           │ Claude 3.5  │          │
│  └──────┬──────┘            └──────┬──────┘           └──────┬──────┘          │
│         │                          │                         │                  │
│         └──────────────────────────┼─────────────────────────┘                  │
│                                    │                                            │
│                                    ▼                                            │
│                    ┌───────────────────────────────┐                            │
│                    │   Orchestrator Lambda         │                            │
│                    │   • Workflow Coordination     │                            │
│                    │   • State Management          │                            │
│                    │   • Checkpoint Creation       │                            │
│                    └───────────────────────────────┘                            │
└────────────────────────────────┬────────────────────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                      KNOWLEDGE & CONTEXT LAYER                                   │
│  ┌──────────────────────────────────┐    ┌──────────────────────────────────┐  │
│  │   Amazon OpenSearch              │    │   S3 Bucket                      │  │
│  │   • Vector Embeddings (k-NN)     │◀───│   • Code Patterns                │  │
│  │   • Semantic Search              │    │   • CDK Templates                │  │
│  │   • Top-5 Results                │    │   • Compliance Rules             │  │
│  │   • Bedrock Titan Embeddings     │    │   • Test Examples                │  │
│  └──────────────────────────────────┘    └──────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                         STATE MANAGEMENT LAYER                                   │
│  ┌──────────────────────────────────┐    ┌──────────────────────────────────┐  │
│  │   DynamoDB                       │    │   S3 Bucket                      │  │
│  │   • Workflow State               │    │   • requirements.md              │  │
│  │   • Document Metadata            │    │   • design.md                    │  │
│  │   • Test Coverage Metrics        │    │   • tasks.md                     │  │
│  │   • Time Metrics (Tm, Tai, Tv)   │    │   • Compliance Reports           │  │
│  │   • Efficiency Coefficient (Ec)  │    │   • Versioned Documents          │  │
│  └──────────────────────────────────┘    └──────────────────────────────────┘  │
└────────────────────────────────┬────────────────────────────────────────────────┘
                                 │ Approved Specs
                                 ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                      CODE GENERATION & DEPLOYMENT LAYER                          │
│  ┌──────────────────────────────────┐    ┌──────────────────────────────────┐  │
│  │   CDK Code Generator (Lambda)    │    │   Test Generator (Lambda)        │  │
│  │   • Parse Design Document        │    │   • Property-Based Tests         │  │
│  │   • Generate TypeScript CDK      │    │   • Unit Tests                   │  │
│  │   • API Gateway Constructs       │    │   • Integration Tests            │  │
│  │   • Lambda Constructs            │    │   • 85% Coverage Enforcement     │  │
│  │   • DynamoDB Constructs          │    │   • Hypothesis/fast-check        │  │
│  │   • IAM Policies (Least Privilege│    │   • 100 iterations per property  │  │
│  │   • Validate with `cdk synth`    │    │                                  │  │
│  └──────────────────────────────────┘    └──────────────────────────────────┘  │
│                                 │                                                │
│                                 ▼                                                │
│                    ┌───────────────────────────────┐                             │
│                    │   Deployment Pipeline         │                             │
│                    │   • CDK Deploy                │                             │
│                    │   • Environment Config        │                             │
│                    │   • Blue-Green Deployment     │                             │
│                    └───────────────────────────────┘                             │
└────────────────────────────────┬────────────────────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                          GENERATED APPLICATION                                   │
│  ┌──────────────────┐    ┌──────────────────┐    ┌──────────────────┐          │
│  │  API Gateway     │───▶│  Lambda          │───▶│  DynamoDB        │          │
│  │  • REST Endpoints│    │  Functions       │    │  Tables          │          │
│  │  • Validation    │    │  • Business Logic│    │  • Application   │          │
│  │  • Throttling    │    │  • 128-3008MB    │    │    Data          │          │
│  └──────────────────┘    │  • 3-900s timeout│    │  • On-Demand     │          │
│                          └──────────────────┘    └──────────────────┘          │
└─────────────────────────────────────────────────────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                         MONITORING & OBSERVABILITY                               │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                        Amazon CloudWatch                                 │   │
│  │  • Logs (All Lambda Functions, Agents, API Gateway)                     │   │
│  │  • Metrics (Efficiency Coefficient, Test Coverage, Latency)             │   │
│  │  • Alarms (Error Rates, Threshold Violations)                           │   │
│  │  • Dashboard (Real-time Workflow Progress)                              │   │
│  │  • X-Ray Tracing (End-to-End Request Tracking)                          │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────────────────────┘
```

## Key Architecture Flows

### 1. Voice-to-Requirements Flow
```
Developer Voice Input (Hindi/Tamil)
    ↓
API Gateway
    ↓
Voice Intake Lambda
    ↓
Bhashini API (Transcription + Translation)
    ↓
Structured Requirements (English)
    ↓
Orchestrator Lambda
    ↓
Step Functions State Machine
    ↓
PM Agent (Bedrock) → requirements.md → S3
```

### 2. Requirements-to-Design Flow
```
requirements.md (Approved)
    ↓
Step Functions triggers Architect Agent
    ↓
Architect Agent queries OpenSearch for patterns
    ↓
Architect Agent (Bedrock) generates:
    • design.md (Architecture, Components, Data Models)
    • Correctness Properties (50 properties)
    ↓
Save to S3 → Update DynamoDB state
```

### 3. Compliance Validation Flow
```
Generated Code/Design
    ↓
Compliance Auditor Agent (Bedrock)
    ↓
Scans for:
    • GST API patterns (GSTIN validation, tax calculation)
    • UPI integration (VPA format, transaction limits)
    • DPDP Act compliance (consent, data minimization)
    ↓
Compliance Report (PASS/FAIL per regulation)
    ↓
Save to S3
```

### 4. Code Generation Flow
```
Approved Specs (requirements.md + design.md + tasks.md)
    ↓
CDK Generator Lambda
    ↓
Generates TypeScript CDK code:
    • API Gateway constructs
    • Lambda function constructs
    • DynamoDB table constructs
    • IAM roles & policies
    ↓
Validates with `cdk synth`
    ↓
Deployment Pipeline → Provision AWS Resources
```

### 5. Test Generation & Enforcement Flow
```
Correctness Properties from design.md
    ↓
Test Generator Lambda
    ↓
Generates:
    • Property-Based Tests (Hypothesis/fast-check, 100 iterations)
    • Unit Tests (Edge cases, error conditions)
    • Integration Tests
    ↓
Run Tests → Calculate Coverage
    ↓
IF coverage < 85% THEN Block Deployment
ELSE Allow Progression
```

## Performance Metrics

### Efficiency Coefficient (Ec)
```
Ec = Tm / (Tm - (Tai + Tv))

Where:
• Tm  = Total manual development time
• Tai = AI automation time saved
• Tv  = Human validation time

Target: Reduce Tv by 70% through automated doc-code syncing
```

## Technology Stack

| Layer | Technology |
|-------|-----------|
| **Language Processing** | Bhashini API (Govt of India), AWS Lambda |
| **AI Agents** | Amazon Bedrock (Claude 3.5 Sonnet, Sarvam-m) |
| **Orchestration** | AWS Step Functions, Lambda |
| **Vector Search** | Amazon OpenSearch (k-NN plugin) |
| **State Management** | DynamoDB, S3 |
| **Code Generation** | AWS CDK (TypeScript/Python) |
| **Testing** | Hypothesis (Python), fast-check (TypeScript) |
| **Monitoring** | CloudWatch, X-Ray |
| **Deployment** | AWS CDK, CloudFormation |

## Security & Compliance

- **IAM**: Least-privilege policies for all resources
- **Encryption**: At-rest (KMS) and in-transit (TLS)
- **Data Residency**: Indian user data stored in India regions
- **Audit Logging**: All operations logged to CloudWatch
- **Compliance**: GST API, UPI, DPDP Act validation built-in

## Scalability

- **Serverless**: Auto-scaling for all compute (Lambda)
- **DynamoDB**: On-demand billing, automatic scaling
- **API Gateway**: Built-in throttling and rate limiting
- **OpenSearch**: Managed service with auto-scaling
- **S3**: Unlimited storage with lifecycle policies
