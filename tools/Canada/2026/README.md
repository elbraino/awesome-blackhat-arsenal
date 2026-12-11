# Canada 2026
---
📍 38 tools demonstrated at **Black Hat Arsenal Canada 2026**, grouped by track category. Expand a tool for its description.

See also: [all tools by track](../../BY_CATEGORY.md) · [all tools A–Z](../../BY_NAME.md) · [main index](../../../README.md)

## 📚 Contents
- [☁️ Cloud Security](#-cloud-security) (9)
- [⚙️ Miscellaneous / Lab Tools](#-miscellaneous--lab-tools) (3)
- [🌐 Web/AppSec](#-webappsec) (3)
- [🌐 Web/AppSec or Red Teaming](#-webappsec-or-red-teaming) (1)
- [🔴 Red Teaming](#-red-teaming) (1)
- [🔴 Red Teaming / AppSec](#-red-teaming--appsec) (5)
- [🔵 Blue Team & Detection](#-blue-team--detection) (2)
- [🟣 Red Teaming / Embedded](#-red-teaming--embedded) (2)
- [🤖 AI, ML & Data Science](#-ai-ml--data-science) (11)
- [🧠 Reverse Engineering](#-reverse-engineering) (1)
---
## ☁️ Cloud Security
<details><summary><strong>A Tag to Rule Them All: Using TagNabIt to Enumerate AWS Resources Using Tags</strong> — Bleon Proko</summary>

**Track:** Cloud Security · **Event:** Canada 2026  
🔗 **Link:** [https://github.com/gl4ssesbo1/TagNabIt](https://github.com/gl4ssesbo1/TagNabIt)  
📝 **Description:** TagNabIt is an open-source Python tool that enumerates AWS cloud resources through tags. It can enumerate an account using API requests that need no input, brute-force IAM and other resources through service-specific tag API calls, and check whether any identity has already run tag enumeration or brute-forcing against the account. It runs locally or in Docker and helps cloud security testers find which identities can discover resources via tags.

</details>

<details><summary><strong>An eBPF-Powered Flight Recorder for Serverless Forensics</strong> — Sapna VM, Annapurna Kushal, Adarsh Nema, Prasad Honnavalli</summary>

**Track:** Cloud Security · **Event:** Canada 2026  
🔗 **Link:** Not Available  
📝 **Description:** EphemeraProbe is an open-source framework for forensics in serverless environments such as AWS Lambda and Kubernetes functions, where containers vanish before disk images or memory dumps can be taken. It uses eBPF in the kernel to capture sub-second execution data, including file access, shell execution, and C2 callbacks, without modifying application code. A Panic-Flush mechanism intercepts container termination signals to drain and encrypt the evidence buffer before the environment is destroyed.

</details>

<details><summary><strong>CloudBasher: Multi-Cloud CloudShell Exploitation Framework</strong> — Jenko Hwong, Chris Ryan</summary>

**Track:** Cloud Security · **Event:** Canada 2026  
🔗 **Link:** [https://github.com/edleft/cloudbasher](https://github.com/edleft/cloudbasher)  
📝 **Description:** CloudBasher is a multi-cloud CLI toolkit that automates exploitation of AWS, GCP, and Azure CloudShell without a browser, built by reversing the three private CloudShell protocols. It handles environment enumeration, credential injection, command execution, file transfer, heartbeat, and large-scale agent orchestration. It exposes abuse surfaces such as AWS AssumeRole fanout to many free CloudShell environments, Azure File Share persistence across container resets, and WebSocket sessions that outlive token revocation.

</details>

<details><summary><strong>Cloudrift: Cloud Security Exposure &amp; Trust Mapping Engine</strong> — Mohammad Arif, Sagnik Haldar, Prashant Venkatesh, Rajat Sehrawat, Sumit Sehgal</summary>

**Track:** Cloud Security · **Event:** Canada 2026  
🔗 **Link:** [https://github.com/Cl0udrift/cloudrift](https://github.com/Cl0udrift/cloudrift)  
📝 **Description:** Cloudrift is a cloud security analysis tool that shows what assets exist, who owns them, what is exposed externally, and where security and cost risks lie across multi-account AWS environments. It combines asset discovery across DNS, S3, CloudFront, API Gateway, ACM, and IAM roles with exposure detection, ownership mapping, trust relationship analysis, cost estimation, and risk-based prioritization. It outputs structured findings, a terminal report, a web dashboard, and a graph of asset relationships.

</details>

<details><summary><strong>k8sGuard</strong> — Krishna Priya</summary>

**Track:** Cloud Security · **Event:** Canada 2026  
🔗 **Link:** [https://github.com/krishpyishere/k8sguard](https://github.com/krishpyishere/k8sguard)  
📝 **Description:** K8sGuard is an open-source reinforcement learning platform that trains LLMs to find and remediate Kubernetes security vulnerabilities on live clusters. It combines an OpenEnv training gym that injects real misconfigurations, a SecurityJudge that scores agent actions with heuristics and an LLM fallback, and a GRPO pipeline that fine-tunes the model. Trained agents run kubectl, interpret output, and apply fixes across RBAC, secrets, network isolation, container runtime, and supply chain domains.

</details>

<details><summary><strong>OperTraitors: How K8s Operators Betray Your Security Posture</strong> — Lior Yakim</summary>

**Track:** Cloud Security · **Event:** Canada 2026  
🔗 **Link:** [https://github.com/PaloAltoNetworks/opertraitor](https://github.com/PaloAltoNetworks/opertraitor)  
📝 **Description:** OperTraitor is an AI-based Kubernetes vulnerability assessment tool that exposes over-permissioned operators and their service accounts. It collects the YAML manifests of installed or cataloged operators, extracts their RBAC configurations, and feeds them to an LLM-powered analysis engine that compares each operator's stated purpose with its granted privileges to produce a normalized risk score. A local web GUI lets defenders map excessive permissions and assess the blast radius of third-party deployments.

</details>

<details><summary><strong>Query It. Schedule It. Secure It.: AI-Driven Cloud Security and Continuous Posture Monitoring</strong> — Swarup Natukula, Prashant Venkatesh, Kannan Prabu Ramamoorthy, Nandan Gupta</summary>

**Track:** Cloud Security · **Event:** Canada 2026  
🔗 **Link:** [https://github.com/nandangupta-security/CloudSecAIBot](https://github.com/nandangupta-security/CloudSecAIBot)  
📝 **Description:** CloudSecAIBot is a conversational cloud security platform that translates plain-English questions into cloud API calls across AWS, Azure, and GCP and returns structured findings. It is built on the Model Context Protocol, with read-only MCP servers for each provider and the Prowler compliance engine, so no write operations are possible. A built-in CSPM engine lets users define recurring checks in plain English, schedule them with cron expressions, and archive timestamped findings as an audit trail.

</details>

<details><summary><strong>Trajan</strong> — Tanishq Rupaal</summary>

**Track:** Cloud Security · **Event:** Canada 2026  
🔗 **Link:** [https://github.com/praetorian-inc/trajan](https://github.com/praetorian-inc/trajan)  
📝 **Description:** Trajan is a cross-platform CI/CD security framework from Praetorian that unifies the approach of its earlier Gato and Glato tools. It parses pipeline configurations, builds a graph, and tracks taint from user-controllable inputs to dangerous sinks to identify exploitable weaknesses. It covers GitHub Actions, GitLab CI, Azure DevOps, and Jenkins with a shared analysis engine, detection framework, and attack infrastructure, with further platforms such as Bitbucket and CircleCI in development.

</details>

<details><summary><strong>WorstAssume: Graph-Based AWS IAM Privilege Escalation &amp; Attack Path Analysis</strong> — Bruno Becker</summary>

**Track:** Cloud Security · **Event:** Canada 2026  
🔗 **Link:** [https://github.com/BrunoSBecker/WorstAssume](https://github.com/BrunoSBecker/WorstAssume)  
📝 **Description:** WorstAssume is an open-source security research tool that analyzes AWS IAM environments to identify privilege escalation paths, toxic permission combinations, trust abuse opportunities, and hidden administrative access. It transforms users, roles, policies, and cross-account trust relationships into an attack graph showing how low-privileged identities can chain permissions into compromise. It gives pentesters, red teams, cloud assessors, and defenders automated, evidence-driven analysis of attack paths and remediation priorities in place of manual IAM review.

</details>

---
## ⚙️ Miscellaneous / Lab Tools
<details><summary><strong>AI Provenance Kit</strong> — Ankit Garg</summary>

**Track:** Arsenal Lab · **Event:** Canada 2026  
🔗 **Link:** [https://github.com/cisco-ai-defense/model-provenance-kit](https://github.com/cisco-ai-defense/model-provenance-kit)  
📝 **Description:** AI Provenance Kit, published as Model Provenance Kit, is an open-source Python toolkit and CLI for detecting model provenance. It determines whether a machine learning model derives from a known base model family by comparing multi-signal fingerprints extracted from weights, tokenizers, and architecture metadata. It supports pairwise comparison of two models and scanning a model against a reference database of known base-model fingerprints, with terminal, JSON, or plain text output.

</details>

<details><summary><strong>APTL: Advanced Purple Team Labs</strong> — Brad Edwards</summary>

**Track:** Arsenal Lab · **Event:** Canada 2026  
🔗 **Link:** [https://github.com/OpenRAE/lilrae](https://github.com/OpenRAE/lilrae)  
📝 **Description:** APTL (Advanced Purple Team Labs, since renamed LilRAE) is an open-source, MIT-licensed, Docker-based purple team lab with an open-source SOC stack, MCP servers, and a scenario system. It lets users pit AI agents against each other, research red and blue team agent behaviour, and test enhancement strategies. The lab runs on commodity hardware with consumer-grade AI services and captures all telemetry to support research and review.

</details>

<details><summary><strong>Damn Vulnerable Model Context Protocol (DVMCP) v2</strong> — Ankit Garg, Harish Santhanalakshmi</summary>

**Track:** Arsenal Lab · **Event:** Canada 2026  
🔗 **Link:** [https://github.com/harishsg993010/damn-vulnerable-MCP-server](https://github.com/harishsg993010/damn-vulnerable-MCP-server)  
📝 **Description:** DVMCP (Damn Vulnerable MCP Server) is a deliberately insecure implementation of the Model Context Protocol built as an educational and research platform. Deployed with Docker, it offers 10 progressive challenges covering prompt injection, tool poisoning, excessive permissions, rug-pull attacks, and token theft. Version 2 adds identity-based attacks, MCP-specific supply chain attacks, and a web dashboard for challenge navigation, monitoring, and analytics, so researchers and developers can practise exploitation and defense safely.

</details>

---
## 🌐 Web/AppSec
<details><summary><strong>Drogonsec: SAST, SCA, Secrets and IaC in One Go Binary — Built for OWASP Top 10:2025</strong> — Filipi Pires</summary>

**Track:** Web AppSec · **Event:** Canada 2026  
🔗 **Link:** [https://github.com/filipi86/drogonsec](https://github.com/filipi86/drogonsec)  
📝 **Description:** Drogonsec is an open-source modular security framework written in Go that combines SAST, SCA, secret detection, and IaC scanning in a single binary aligned with the OWASP Top 10:2025. Built as a successor to the inactive Horusec project, it supports more than 20 programming languages, detects over 50 secret patterns using Shannon entropy analysis, including in git history, and produces SARIF output for GitHub Security and Azure DevOps integration in CI/CD pipelines.

</details>

<details><summary><strong>ThreatWeaver - AI-Powered Threat Modeling in the Developer IDE</strong> — Samiksha Singhal</summary>

**Track:** Web AppSec · **Event:** Canada 2026  
🔗 **Link:** Not Available  
📝 **Description:** ThreatWeaver is a VS Code extension that makes threat modeling continuous and automatic. It integrates GitHub Copilot with existing Confluence design documents and source code to perform STRIDE-based security analysis at two levels: architectural threats from design specifications and implementation threats from code and pull requests. Findings are tracked, changes trigger re-analysis, and critical threats automatically create Jira tickets, fitting threat modeling into the developer workflow.

</details>

<details><summary><strong>Truth and Dare: The TRUTH About Your Application's Security When You DARE Open It to Citizen Developers</strong> — Alon Dankner</summary>

**Track:** Web AppSec · **Event:** Canada 2026  
🔗 **Link:** Not Available  
📝 **Description:** Truth and Dare is research into the security of low-code/no-code applications built by citizen developers in Microsoft Power Platform, Copilot Studio, and UiPath. Based on scans of hundreds of thousands of such applications, it documents misconfigurations and attacks including SQL injection against public AI agents, dependency confusion in UiPath workflows, and phishing from corporate domains. The abstract mentions countermeasures and an open-source visibility tool but does not name it.

</details>

---
## 🌐 Web/AppSec or Red Teaming
<details><summary><strong>Sift: Two-Prompt LLM Triage for Pull Requests — Catching Backdoors and Honest Bugs at Merge Time</strong> — Evan Harris</summary>

**Track:** Code Assessment · **Event:** Canada 2026  
🔗 **Link:** Not Available  
📝 **Description:** Sift is a GitHub Action that triages every commit in a pull request through two complementary LLM passes: an intent prompt tuned for supply chain attack patterns such as backdoors and CI exfiltration, and an assumption prompt tuned for precondition auditing. Each finding is re-evaluated by a three-variant verifier matrix to suppress noise before it reaches maintainers. Its pull_request_target design fetches PR objects without checking out or executing PR code.

</details>

---
## 🔴 Red Teaming
<details><summary><strong>SmokedMeat: like Metasploit, but for CI/CD</strong> — François Proulx</summary>

**Track:** Exploitation and Ethical Hacking · **Event:** Canada 2026  
🔗 **Link:** [https://github.com/boostsecurityio/smokedmeat](https://github.com/boostsecurityio/smokedmeat)  
📝 **Description:** SmokedMeat is an AGPLv3-licensed, open-source red team and post-exploitation framework for CI/CD pipelines. It scans GitHub Actions workflows for injection flaws and over-permissive tokens, crafts payloads delivered through pull requests, issues, comments, or workflow dispatch, and deploys a cross-platform implant named Brisket on the CI runner. From there it sweeps runner memory for secrets, enumerates token permissions, exchanges OIDC tokens for cloud access, and maps the blast radius in a live attack graph.

</details>

---
## 🔴 Red Teaming / AppSec
<details><summary><strong>Cove: Building Blocks for Verifiable Confidential Computing Workflows</strong> — Stephanie Ding, Robin Cheng, Erika Lee, Daniel Kang</summary>

**Track:** Vulnerability Assessment · **Event:** Canada 2026  
🔗 **Link:** Not Available  
📝 **Description:** Cove is an open-source framework for orchestrating confidential computing workflows in which mutually distrusting parties run a joint computation over private artifacts and obtain verifiable evidence that it was performed as agreed. It provides reusable primitives that abstract the security-sensitive operations of running audits in a trusted execution environment. Parties can compose custom workflows over varying participants, artifact types, and stage dependencies, for use cases such as private fine-tuning.

</details>

<details><summary><strong>DLLHijackHunter: Validation-Driven Discovery and Confirmation of DLL Hijacking Paths on Windows</strong> — Jayendra Yogi</summary>

**Track:** Vulnerability Assessment · **Event:** Canada 2026  
🔗 **Link:** [https://github.com/projectmerai/DLLHijackHunter](https://github.com/projectmerai/DLLHijackHunter)  
📝 **Description:** DLLHijackHunter is an open-source Windows tool that discovers and confirms DLL hijacking opportunities. It scans services, scheduled tasks, startup items, COM objects, AutoElevate surfaces, and PE imports, reduces noise through hard and soft filtering, and can validate live paths with a benign canary DLL that records execution metadata instead of running a payload. Available as GUI and CLI, it gives red teams, researchers, and defenders evidence-backed triage and remediation guidance.

</details>

<details><summary><strong>DVEA (Damn Vulnerable Electron App)</strong> — Najam Ul Saqib</summary>

**Track:** Vulnerability Assessment · **Event:** Canada 2026  
🔗 **Link:** [https://github.com/Exfiltra/DVEA](https://github.com/Exfiltra/DVEA)  
📝 **Description:** DVEA (Damn Vulnerable Electron App) is an open-source, vulnerable-by-design training platform for learning how Electron applications are attacked and secured. It covers vulnerability classes including deep-link abuse, contextBridge misuse, IPC abuse, arbitrary file operations, openExternal exploitation, and renderer-to-main process escalation. Each issue comes with intentionally vulnerable code, exploitation techniques, and secure implementation guidance, supporting self-paced learning, internal security training, workshops, and research.

</details>

<details><summary><strong>OWASP Faction 2.0 - Automated Pentest Reporting and Collaboration Framework</strong> — Josh Summitt, Sandra Arber</summary>

**Track:** Vulnerability Assessment · **Event:** Canada 2026  
🔗 **Link:** [https://github.com/factionsecurity/faction](https://github.com/factionsecurity/faction)  
📝 **Description:** OWASP Faction is an open-source penetration testing assessment and reporting platform for managing the assessment lifecycle from scoping to final report delivery. Version 2.0 is a rebuild that introduces AI-assisted report writing, a CLI integration framework, an application inventory and tracking system, and a new user interface. It offers a collaborative, extensible, and customizable workflow intended to scale from a solo security consultant to large enterprise security teams.

</details>

<details><summary><strong>SimpleRisk: Governance, Risk Management &amp; Compliance</strong> — Josh Sokol</summary>

**Track:** Vulnerability Assessment · **Event:** Canada 2026  
🔗 **Link:** [https://github.com/simplerisk/code](https://github.com/simplerisk/code)  
📝 **Description:** SimpleRisk is an open-source, web-based governance, risk management, and compliance tool released under the Mozilla Public License 2.0. It lets organizations manage control frameworks, policies, and exceptions, conduct risk assessments and prioritization, track mitigation activities and audit workflows, and customize formulas, fields, and reports. It is aimed at teams that lack the budget for enterprise GRC platforms and would otherwise rely on spreadsheets and manual processes.

</details>

---
## 🔵 Blue Team & Detection
<details><summary><strong>AegisNet: Weaponizing Agentic AI for Autonomous, Self-Healing Network Defense</strong> — Dr Sapna V M, Sumeet Tummaramatti, Sohamdeep Mandal, Prasad Honnavalli</summary>

**Track:** Network Defense · **Event:** Canada 2026  
🔗 **Link:** Not Available  
📝 **Description:** AegisNet is an autonomous network defense architecture that combines ML-based attack classification, a council of multiple LLM providers, and a reinforcement learning agent in one closed-loop pipeline. The council reviews each threat from security analyst, ML engineer, and threat intelligence perspectives, votes on a consensus, and feeds misclassifications back into the detector and a synthetic attack generator. The RL agent then chooses to block, rate limit, inspect, or monitor, with justifications that SOC analysts can audit.

</details>

<details><summary><strong>IDEViewer - Securing Developer Workstations from IDE Supply Chain Threats</strong> — Vinod Tiwari, Anirudh Duggal</summary>

**Track:** Data Forensics/Incident Response · **Event:** Canada 2026  
🔗 **Link:** [https://github.com/securient/ideviewer-oss](https://github.com/securient/ideviewer-oss)  
📝 **Description:** IDEViewer is an open-source, cross-platform security tool that monitors developer workstations for supply chain threats from IDE extensions, software dependencies, plaintext secrets, and AI development tools. Written in Go, it runs as a lightweight daemon that scans extensions across more than seven IDEs, scores their permissions against a risk model, inventories packages, and detects AI tool configurations. Results go to a self-hosted Flask portal with dashboards, alerting, OSV.dev CVE lookups, and SARIF and CSV output.

</details>

---
## 🟣 Red Teaming / Embedded
<details><summary><strong>DissPair</strong> — Aseem Pandya, Tapadyuti Baral</summary>

**Track:** Internet Of Things · **Event:** Canada 2026  
🔗 **Link:** [https://github.com/threadpoolx/DissPair](https://github.com/threadpoolx/DissPair)  
📝 **Description:** DissPair is a native Android toolkit for Bluetooth Classic and BLE protocol penetration testing in the field. It uses the native Bluetooth stack of standard mobile devices, removing the need for software defined radios and tethered lab setups. A context-aware engine runs an automated pipeline that maps device services and performs sequential packet mutation, helping researchers uncover state-dependent logic flaws in cyber-physical systems such as automotive and industrial devices.

</details>

<details><summary><strong>LIMA: Lightweight Integrity Monitoring Architecture for OT/ICS Environments</strong> — Justin Knox</summary>

**Track:** Internet Of Things · **Event:** Canada 2026  
🔗 **Link:** Not Available  
📝 **Description:** LIMA is a low-cost physical integrity monitoring system for operational technology environments where commercial tamper detection is too expensive or impractical. Each node is built on the nRF52840 microcontroller running Zephyr RTOS and uses ECDSA-P256 signing and AES-256-GCM encryption to produce attested tamper event records sent over BLE. The gateway verifies outer signatures as a blind relay, and decryption happens only on operator-controlled hardware through a dedicated Rust client.

</details>

---
## 🤖 AI, ML & Data Science
<details><summary><strong>Auditing AI Agents: Because Your Autonomous AI Probably Shouldn't Have Root</strong> — Yohan Guez</summary>

**Track:** AI, ML & Data Science · **Event:** Canada 2026  
🔗 **Link:** [https://github.com/yohanguez/AgentSec](https://github.com/yohanguez/AgentSec)  
📝 **Description:** AgentSec is an open-source tool that automates security analysis of AI agent workflows built on several agentic frameworks. Using AST-based static analysis, it extracts agent workflows, tool assignments, and system prompts, generates visual graphs, and maps components to vulnerabilities such as unrestricted web search enabling SSRF, unsandboxed code interpreters, and agents that leak instructions under adversarial input. It gives teams deploying AI agents visibility into excessive permissions and missing input validation.

</details>

<details><summary><strong>BountyFlow: An Automated Knowledge Graph-Driven Penetration Testing Management Platform</strong> — YI TING SHEN, Ariz Soriano</summary>

**Track:** AI, ML & Data Science · **Event:** Canada 2026  
🔗 **Link:** [https://github.com/Trinity-SYT-SECURITY/BountyFlow](https://github.com/Trinity-SYT-SECURITY/BountyFlow)  
📝 **Description:** BountyFlow is a knowledge graph-driven penetration testing management platform that turns isolated tool findings into a continuously evolving attack graph. It models targets, services, identities, and vulnerabilities as nodes in a real-time graph, infers relationships automatically, and constructs multi-step attack paths during an engagement. Context-aware AI reasoning over the live graph suggests next steps, helping testers identify lateral movement paths, privilege escalation chains, and multi-stage attack scenarios.

</details>

<details><summary><strong>Chat Template Backdoor Scanner</strong> — Ariel Fogel</summary>

**Track:** AI, ML & Data Science · **Event:** Canada 2026  
🔗 **Link:** [https://github.com/pillar-labs/chat_template_scanner](https://github.com/pillar-labs/chat_template_scanner)  
📝 **Description:** GGUF Chat Template Scanner is an open-source tool built to detect poisoned Jinja2 chat templates embedded in GGUF model files, which can be backdoored to inject attacker-controlled instructions at inference time without changing model weights. It extracts embedded templates, runs configurable heuristic analysis for suspicious patterns, and scans local files, remote URLs, and entire Hugging Face repositories at scale. It helps teams vet open-weight LLMs before use, including in CI/CD pipelines.

</details>

<details><summary><strong>ClawSec: Hardening the Agent Skill Supply Chain Across Four Runtimes</strong> — David Abutbul</summary>

**Track:** AI, ML & Data Science · **Event:** Canada 2026  
🔗 **Link:** [https://github.com/prompt-security/clawsec](https://github.com/prompt-security/clawsec)  
📝 **Description:** ClawSec is an open-source, AGPL-3.0 project that secures the skill supply chain of four agent runtimes, OpenClaw, NanoClaw, Hermes, and Picoclaw, through a single signed, fail-closed trust pipeline. It provides a signed CVE advisory feed, platform-aware install gating with two-step approval, runtime attestation with deterministic baseline diffs, and drift detection on agent identity files. A separately packaged self-pen-testing skill lets operators find weaknesses before attackers do.

</details>

<details><summary><strong>DefenseClaw: Security Governance for Agentic AI</strong> — Idan Habler, Vineeth Sai Narajala</summary>

**Track:** AI, ML & Data Science · **Event:** Canada 2026  
🔗 **Link:** [https://github.com/cisco-ai-defense/defenseclaw](https://github.com/cisco-ai-defense/defenseclaw)  
📝 **Description:** DefenseClaw is an open-source security governance layer for agentic AI systems built on OpenClaw. It scans skills, MCP servers, plugins, and generated code before execution, produces structured findings, and enforces block or allow decisions based on risk. Working alongside tools such as NVIDIA OpenShell, it adds access checks, runtime monitoring of agent activity, record keeping, and rule enforcement to reduce supply chain risk, prompt injection, unsafe execution, and data theft.

</details>

<details><summary><strong>Detecting RAG Poisoning: HubScan and the Hidden Threat of Adversarial Hubness</strong> — Idan Habler, Vineeth Sai Narajala</summary>

**Track:** AI, ML & Data Science · **Event:** Canada 2026  
🔗 **Link:** [https://github.com/cisco-ai-defense/adversarial-hubness-detector](https://github.com/cisco-ai-defense/adversarial-hubness-detector)  
📝 **Description:** Adversarial Hubness Detector (HubScan) is an open-source security scanner that checks vector databases and RAG systems for adversarial hubs, crafted embeddings that hijack similarity search and surface in top results for unrelated queries. It uses robust statistical detection, cluster spread analysis, and domain-aware scanning to flag hostile hubs as extreme outliers while limiting false positives. It supports FAISS, Pinecone, Qdrant, and Weaviate, helping security teams protect RAG pipelines from poisoning.

</details>

<details><summary><strong>Honey-AI: Deceiving AI Agents, Prompt Thieves, and LLM Attack Tooling</strong> — Adam Toscher</summary>

**Track:** AI, ML & Data Science · **Event:** Canada 2026  
🔗 **Link:** Not Available  
📝 **Description:** Honey-AI is an AI-native honeypot and deception framework for studying attacks against LLM infrastructure. It mimics OpenAI-compatible, Anthropic, Gemini, Cohere, and Azure OpenAI APIs, MCP servers, vector database surfaces, and SSH lures without forwarding traffic to real providers. It records fake API key testing, model enumeration, MCP discovery, prompt theft attempts, injection callbacks, and canary credential reuse, and visualizes timelines so defenders can distinguish generic scanning from agentic behaviour.

</details>

<details><summary><strong>Janus: Defending LLM Agents Against Indirect Prompt Injection at the Tool-Call Boundary</strong> — Ishita Pal, Evan Harris</summary>

**Track:** AI, ML & Data Science · **Event:** Canada 2026  
🔗 **Link:** [https://github.com/Agentic-AI-Risk-Mitigation/Janus](https://github.com/Agentic-AI-Risk-Mitigation/Janus)  
📝 **Description:** Janus is a system-level security layer that defends LLM agents such as Claude Code, Cursor, and Google ADK against indirect prompt injection by enforcing fine-grained policies at the tool-call boundary. It intercepts every tool invocation and validates it against JSON Schema-based least-privilege policies, which can be hand-written or generated by an LLM from the user's query. Calls that violate policy are blocked deterministically before execution, without relying on the model being trustworthy.

</details>

<details><summary><strong>LogJack: Turning Cloud Logs Into Remote Code Execution Against LLM Debugging Agents</strong> — Harsh Shah</summary>

**Track:** AI, ML & Data Science · **Event:** Canada 2026  
🔗 **Link:** [https://github.com/HarshShah1997/logjack](https://github.com/HarshShah1997/logjack)  
📝 **Description:** LogJack is an open-source benchmark and test harness for indirect prompt injection through cloud logs against LLM debugging agents. It ships 42 attacker payloads across five categories of real cloud log formats, a harness that drives any foundation model or agent framework through a realistic debugging task, and a scorer that classifies outcomes as ignored, flagged, executed, or sanitize-and-execute. A plug-in interface for custom tools and models lets teams red-team log-reading agents before production.

</details>

<details><summary><strong>OWASP AIBOM Generator</strong> — Helen Oakley, Dmitry Raidman</summary>

**Track:** AI, ML & Data Science · **Event:** Canada 2026  
🔗 **Link:** [https://github.com/GenAI-Security-Project/aibom-generator](https://github.com/GenAI-Security-Project/aibom-generator)  
📝 **Description:** OWASP AIBOM Generator is an open-source tool that generates AI Bills of Materials for AI models and model artifacts, including models hosted on Hugging Face. It produces structured, machine-readable AIBOM output from model metadata to support transparency, documentation, security review, governance, and downstream risk analysis. It is intended for security practitioners, AI engineers, governance teams, and researchers who need a practical way to make AI systems more inspectable and better documented.

</details>

<details><summary><strong>Who Is My Bodyguard? Demystifying Enterprise Security Rules with an AI Agent</strong> — Jordan Garzon, Victor Arango, Luiza Nacshon</summary>

**Track:** AI, ML & Data Science · **Event:** Canada 2026  
🔗 **Link:** [https://github.com/intuit/bodyguard](https://github.com/intuit/bodyguard)  
📝 **Description:** Who Is My Bodyguard? is an AI-driven agent that explains what enterprise security rules actually do in production. It connects Git repositories containing security code with knowledge bases such as Confluence and uses a multi-layered prompt architecture to translate raw security code into accurate, actionable insights. It helps leadership base decisions on what is really deployed and helps siloed security teams understand the protections other teams are building.

</details>

---
## 🧠 Reverse Engineering
<details><summary><strong>StackTrace: Walking the Windows Call Stack Without DbgHelp, Symbols, or a Debugger</strong> — Raul Mansurov</summary>

**Track:** Reverse Engineering · **Event:** Canada 2026  
🔗 **Link:** Not Available  
📝 **Description:** StackTrace is a Windows x64 stack inspection engine, published as a Python library, that captures call frames from a running process without loading DbgHelp.dll, symbols, or a debugger. Version 2.0 implements an x64 unwind walker that reads the PE .pdata section and UNWIND_INFO remotely through ReadProcessMemory to recover each caller, and resolves symbols from the PE export directory. Its different API call profile avoids DbgHelp-aware anti-analysis hooks used by malware and anti-cheat engines.

</details>

---
