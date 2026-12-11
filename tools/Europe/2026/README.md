# Europe 2026
---
📍 78 tools demonstrated at **Black Hat Arsenal Europe 2026**, grouped by track category. Expand a tool for its description.

See also: [all tools by track](../../BY_CATEGORY.md) · [all tools A–Z](../../BY_NAME.md) · [main index](../../../README.md)

## 📚 Contents
- [☁️ Cloud Security](#-cloud-security) (5)
- [⚙️ Miscellaneous / Lab Tools](#-miscellaneous--lab-tools) (8)
- [🌐 Web/AppSec](#-webappsec) (5)
- [🌐 Web/AppSec or Red Teaming](#-webappsec-or-red-teaming) (5)
- [🔍 OSINT](#-osint) (2)
- [🔴 Red Teaming](#-red-teaming) (9)
- [🔴 Red Teaming / AppSec](#-red-teaming--appsec) (8)
- [🔵 Blue Team & Detection](#-blue-team--detection) (12)
- [🟣 Red Teaming / Embedded](#-red-teaming--embedded) (1)
- [🤖 AI, ML & Data Science](#-ai-ml--data-science) (17)
- [🧠 Reverse Engineering](#-reverse-engineering) (6)
---
## ☁️ Cloud Security
<details><summary><strong>Cloudrift: Cloud Security Exposure &amp; Trust Mapping Engine</strong> — Mohammad Arif, Prashant Venkatesh, Rohit Hadge, Adlin Seedon D'Souza</summary>

**Track:** Cloud Security · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/Cl0udrift/cloudrift](https://github.com/Cl0udrift/cloudrift)  
📝 **Description:** Cloudrift is a cloud security analysis tool that shows what assets exist, who owns them, what is externally exposed, and where security and cost risks lie across multi-account AWS environments. It combines asset discovery across DNS, S3, CloudFront, API Gateway, ACM, and IAM roles with exposure detection, ownership mapping across AWS Organizations, trust relationship analysis, cost estimation, and risk-based prioritization. Findings are delivered as structured output, a terminal report, and a web dashboard.

</details>

<details><summary><strong>Mapping Shadows in the Cloud: Exploring Google Cloud Attack Paths with GCP-Hound and OpenGraph</strong> — Faiz Karim</summary>

**Track:** Cloud Security · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/F41zK4r1m/GCP-Hound](https://github.com/F41zK4r1m/GCP-Hound)  
📝 **Description:** GCP-Hound is an open-source tool that automates the discovery of attack paths in Google Cloud Platform. Using BloodHound's OpenGraph, it turns privilege chains, secret access, and service account impersonation scenarios into BloodHound-style graphs. Mapping these relationships helps security teams expose hidden identity risks and visualise cloud security in their GCP environments.

</details>

<details><summary><strong>PORTA: Automated Trust Boundary Testing for Identity Brokers</strong> — Zixu Zhou, David Lie, Xiangyu Guo, Ilya Grishchenko</summary>

**Track:** Cloud Security · Web AppSec · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/dlgroupuoft/PORTA](https://github.com/dlgroupuoft/PORTA)  
📝 **Description:** PORTA is a testing tool for identity brokers, the components that translate an identity provider authentication session into a session for a downstream application. It uses LLMs to instantiate five generic invariants for the broker under test and to generate request sequences that try to violate them. The sequences run against a live instance, and a deterministic engine decides the outcome from the broker's actual responses, helping researchers find trust translation vulnerabilities.

</details>

<details><summary><strong>RBAC Atlas: Mapping Real-World Kubernetes Permissions and Exposing Risky Projects</strong> — Lenin Huerta</summary>

**Track:** Cloud Security · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/Alevsk/rbac-atlas](https://github.com/Alevsk/rbac-atlas)  
📝 **Description:** RBAC Atlas is a curated database of identities and their associated Role Based Access Control policies across popular Kubernetes open-source projects. Each entry carries security annotations that highlight granted permissions, potential risks, and possible abuse scenarios. It is built on rbac-scope, a tool for analyzing the RBAC policies used by Kubernetes Operators, and helps practitioners spot overly permissive policies that could enable lateral movement or cluster takeover.

</details>

<details><summary><strong>Spotter - Universal Kubernetes Security Engine</strong> — Madhu Akula</summary>

**Track:** Cloud Security · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/madhuakula/spotter](https://github.com/madhuakula/spotter)  
📝 **Description:** Spotter is an open-source tool for securing Kubernetes clusters throughout their lifecycle. It uses CEL (Common Expression Language), which is native to Kubernetes, for policy definitions, giving unified security scanning across development, the CLI, CI/CD, admission controllers, deployments, runtime, and continuous monitoring. It supports both enforcement and monitoring modes, and its policies can be mapped to industry standards such as CIS and MITRE ATT&CK.

</details>

---
## ⚙️ Miscellaneous / Lab Tools
<details><summary><strong>AgentSec-CTF</strong> — Aamiruddin Syed</summary>

**Track:** Arsenal Lab · Exploitation and Ethical Hacking · **Event:** Europe 2026  
🔗 **Link:** Not Available  
📝 **Description:** AgentSec-CTF is an open-source, containerized attack range that turns OWASP ASI04 (Agentic Supply Chain Vulnerabilities) into 13 scored, runnable challenges. Its three modules cover core supply chain attacks such as typosquatting, malicious MCP servers and RAG poisoning, an MCP ecosystem scenario built around a simulated email agent, and a Skill Lab targeting agent-to-agent skill trust. Every challenge has a toggleable guardrail showing both exploit and mitigation.

</details>

<details><summary><strong>AI Wargame</strong> — Pedram Hayati, Davide Cioccia, Harley Wilson</summary>

**Track:** Arsenal Lab · **Event:** Europe 2026  
🔗 **Link:** Not Available  
📝 **Description:** AI Wargame is an attack and defence game in which each player receives an AI chatbot holding a secret. Players harden their own chatbot by editing and pushing changes to its source code repository while attacking other players' chatbots to extract their secrets. It follows a king-of-the-hill format where the chatbot that survives longest wins, and it is open to all skill levels.

</details>

<details><summary><strong>Anthropic-Cybersecurity-Skills: A Structured AI-Native Knowledge Base for Autonomous Security Agents</strong> — Mahipal Mahipal</summary>

**Track:** Arsenal Lab · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/mukul975/Anthropic-Cybersecurity-Skills](https://github.com/mukul975/Anthropic-Cybersecurity-Skills)  
📝 **Description:** Anthropic-Cybersecurity-Skills is an open-source library of more than 817 structured cybersecurity skills across 29 domains for AI agents, covering areas such as forensics, threat hunting, cloud and Kubernetes security, Active Directory, OT/ICS, malware analysis, and LLM security. Each skill packages a practitioner workflow in the agentskills.io format and maps to MITRE ATT&CK, ATLAS, D3FEND and F3, NIST CSF 2.0, and the NIST AI RMF. It includes a validator and CI linter.

</details>

<details><summary><strong>CyberCity - ICS/OT Cybersecurity Training Platform</strong> — G Khartheesvar, Litesh Ghute, Ashish Bhangale</summary>

**Track:** Arsenal Lab · Exploitation and Ethical Hacking · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/ine-labs/cybercity](https://github.com/ine-labs/cybercity)  
📝 **Description:** CyberCity is an open-source, scenario-based ICS/OT cybersecurity training platform in which practitioners execute real attack patterns against live simulations running industrial protocols. Scenarios include manipulating Modbus registers to open a dam sluice gate, disabling an SNMP conflict monitor on traffic lights, and running an Industroyer-style cascade against an IEC 61850 substation, with the physical consequences shown in real time. It provides a safe, reproducible environment for learning critical infrastructure attacks.

</details>

<details><summary><strong>Isopod: Wireless UART Implant for Hardware Security Research</strong> — Metehan Arslan</summary>

**Track:** Arsenal Lab · Internet Of Things · **Event:** Europe 2026  
🔗 **Link:** Not Available  
📝 **Description:** Isopod is a low-cost, ESP32-based hardware implant framework that demonstrates the risks of unprotected UART debug interfaces in embedded and IoT devices. It bridges a target's UART to WiFi, BLE, or ESP-NOW and includes a bytecode virtual machine that runs pre-compiled JSON attack scripts autonomously, using pattern matching to intercept boot processes and brute-force logins. With an optional MOSFET it can simulate button presses and perform voltage glitching for hardware security researchers.

</details>

<details><summary><strong>NOCgentic: Hands-On Threat Hunting with Live Black Hat Data</strong> — Mike Spicer, James Pope, Shaun Price</summary>

**Track:** Arsenal Lab · Data Forensics/Incident Response · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/bhnoc/NOCgentic](https://github.com/bhnoc/NOCgentic)  
📝 **Description:** NOCgentic is an open-source multi-agent threat hunting tool built by the Black Hat NOC team to help secure the conference network. It takes an analyst's questions and ideas and dispatches agents to search network telemetry for threats and network conditions. It is connected to the same data that threat analysts use in the Black Hat NOC.

</details>

<details><summary><strong>Shipcrawler: AI-Powered Maritime OSINT Platform</strong> — Ahmed Nagi Nasr</summary>

**Track:** Arsenal Lab · Internet Of Things · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/ahmdngi/shipCrawler](https://github.com/ahmdngi/shipCrawler)  
📝 **Description:** Shipcrawler is an AI-powered OSINT investigation platform built for maritime security. It deploys AI agents to scan a vessel's digital attack surface, covering Equasis registry lookups, AIS tracking, Shodan-based internet exposure discovery, and vulnerability assessment. Each investigation phase is streamed live to the browser over SSE, and the platform produces structured outputs including an analyst report, a red-team playbook, and detection rules. It builds on the OSINT Maritime Framework.

</details>

<details><summary><strong>SkillsGoat: Learn It Yourself. Benchmark Your Scanner.</strong> — Nandan Gupta, Prashant Venkatesh, Kannan Prabu Ramamoorthy, Swarup Natukula</summary>

**Track:** Arsenal Lab · Code Assessment · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/nandangupta-security/SkillsGoat](https://github.com/nandangupta-security/SkillsGoat)  
📝 **Description:** SkillsGoat is an open-source corpus of deliberately malicious AI agent skills, modeled on WebGoat, in which each example is labeled with the correct answer. Users work through the examples to learn patterns such as instructions hidden in a referenced file, exfiltration disguised as a backup, excessive permissions, and split payloads. The same labels serve as ground truth for benchmarking, so any skill scanner can be run against the corpus and graded.

</details>

---
## 🌐 Web/AppSec
<details><summary><strong>CHAMELEON-REN: Advancing the OWASP Web Application Honeypot Project with Adaptive, Dynamic Education-Sector Persona's</strong> — Adrian Winckles, Gautam Mahesh Juvarajiya</summary>

**Track:** Web AppSec · Network Defense · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/OWASP/Honeypot-Project](https://github.com/OWASP/Honeypot-Project)  
📝 **Description:** CHAMELEON-REN is a Dockerised, stimulus-driven honeypot framework that extends the OWASP Web Application Honeypot Project. It dynamically adapts its identity, exposed paths, and technology stack in response to probing behaviour, rotating education-sector personas such as virtual learning environments, student records, finance/ERP, and research portals. The aim is to sustain engagement from automated scanners and adversaries that abandon static honeypots, with telemetry capture and structured logging for defenders.

</details>

<details><summary><strong>From Diagram to Defense: Automated Threat Modeling with AI</strong> — saddam hussain</summary>

**Track:** Web AppSec · AI, ML & Data Science · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/PhonePe/blanc](https://github.com/PhonePe/blanc)  
📝 **Description:** Blanc is an open-source threat modeling studio that identifies and manages security risks directly from design artifacts such as architecture diagrams, sequence diagrams, and product or business requirement documents. It guides teams through structured questions on data flows, trust boundaries, authentication, and exposure to generate context-specific threats, and exports assessments as Markdown for review, version control, or use by coding agents. It gives security and engineering teams a shared view of applications, features, and assessments.

</details>

<details><summary><strong>GitAlerts 2.0: From Leak Detection to AI-Driven Secret Hunting</strong> — Nikhil Mittal</summary>

**Track:** Web AppSec · Data Forensics/Incident Response · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/boringtools/git-alerts-api](https://github.com/boringtools/git-alerts-api)  
📝 **Description:** GitAlerts 2.0 is a self-hosted secret-hunting platform that finds credentials and sensitive data leaked in the personal and shadow GitHub repositories of an organisation's developers. Built on a Django REST API, Celery workers, and a React UI, it offers seven discovery vectors across org repos, org members, and GitHub Advanced Search, with filtering to reduce false positives. An MCP server lets an AI agent launch scans and triage findings for bug bounty hunters and red teams.

</details>

<details><summary><strong>InQL - Burp Extension for Advanced GraphQL Testing</strong> — Bartłomiej Górkiewicz</summary>

**Track:** Web AppSec · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/doyensec/inql](https://github.com/doyensec/inql)  
📝 **Description:** InQL is an open-source Burp Suite extension for security testing of GraphQL endpoints. It helps researchers explore schemas, identify misconfigurations, and test for vulnerabilities such as resource exhaustion, and it can reconstruct schemas from historical HTTP request logs and JavaScript bundles when introspection is disabled. It also finds circular references automatically and sorts schema operations by their potential security risk.

</details>

<details><summary><strong>Patterns Over Findings: What Large-Scale Code Scanning Reveals About AppSec Debt</strong> — Filipi Pires</summary>

**Track:** Web AppSec · Code Assessment · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/filipi86/drogonsec](https://github.com/filipi86/drogonsec)  
📝 **Description:** DrogonSec is an open-source application security scanner written in Go that combines SAST, SCA, secret detection, and IaC analysis for more than 20 languages in a single binary, with the engines running concurrently. An integrated AI remediation engine generates fix suggestions specific to the language, framework, and finding type. Findings carry CWE mapping and CVSS 3.1 scores and can be exported as text, JSON, SARIF 2.1, or HTML for developers and CI pipelines.

</details>

---
## 🌐 Web/AppSec or Red Teaming
<details><summary><strong>Aegis of the Vulnerable: Consensus-Driven AI SAST</strong> — Can Oztas</summary>

**Track:** Code Assessment · AI, ML & Data Science · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/canoztas/aegis](https://github.com/canoztas/aegis)  
📝 **Description:** Aegis is an open-source framework for AI-based static application security testing that runs a panel of models over the same code behind one provider-agnostic interface. It supports HuggingFace classifiers such as CodeBERT and VulBERTa, cloud LLMs, local models through Ollama, classical ML detectors, and agentic providers such as Claude Code. A consensus engine merges the independent findings using union, majority, weighted, judge, or cascade strategies.

</details>

<details><summary><strong>Beetle: Explainable Mobile SAST</strong> — Althaf Noushad</summary>

**Track:** Code Assessment · Reverse Engineering · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/f3rb123/beetle](https://github.com/f3rb123/beetle)  
📝 **Description:** Beetle is an open-source, offline-first static analysis platform for Android and iOS applications, with support for Flutter and React Native. Each finding is tied to an exact source file and line, backed by evidence, classified as application-owned or library-owned, and assigned a confidence tier. It correlates findings into attack chains only when an inter-procedural taint flow links entry component to sink, maps coverage to OWASP MASVS, and exports PDF, SARIF, and CycloneDX SBOM.

</details>

<details><summary><strong>Eren: Reachability Triage for Fuzz Harnesses vs. Production Routes</strong> — Cem Onat Karagun</summary>

**Track:** Code Assessment · Reverse Engineering · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/cemonatk/eren-reach](https://github.com/cemonatk/eren-reach)  
📝 **Description:** Eren is a reachability triage tool that compares a fuzz harness entry point with one or more declared production input boundaries. It builds a Clang-based call model, traces each side to selected operations, and shows where the paths meet, reporting UNKNOWN and naming the stopping point when an indirect call or incomplete body blocks the trace. An LLM can optionally draft the input specification, and the tool runs in a terminal or a local web UI.

</details>

<details><summary><strong>Nika: Cross-File Taint Analysis for Java Microservices with AI-Assisted Exploitability Analysis</strong> — Vaibhav Rajput, Praveen Kanniah</summary>

**Track:** Code Assessment · Web AppSec · **Event:** Europe 2026  
🔗 **Link:** Not Available  
📝 **Description:** Nika is an open-source static application security testing framework for Java that performs deterministic, cross-file interprocedural taint analysis using a Code Property Graph. It traces untrusted input across controllers, services, and repositories to sensitive sinks, detecting issues such as SQL injection, command injection, SSRF, XXE, and insecure deserialization. Teams can add custom sources, sinks, sanitizers, and OpenGrep rules, use diff-aware scanning in code review, and enable optional AI-assisted exploitability prioritisation.

</details>

<details><summary><strong>Thorfinn: Automated DAST for Android Apps</strong> — Vishal Saini, Praveen Kanniah</summary>

**Track:** Code Assessment · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/PhonePe/thorfinn](https://github.com/PhonePe/thorfinn)  
📝 **Description:** Thorfinn is an open-source tool that finds and validates client-side vulnerabilities in Android applications, such as WebView hijacking and intent redirection. It extracts the APK from a connected device or emulator and combines Android-aware taint analysis, manifest auditing, pattern checks, and hardcoded secret detection. Findings are triaged by an LLM, and for likely true positives it generates proof-of-concept payloads, executes them on the device, and collects runtime evidence in an HTML report.

</details>

---
## 🔍 OSINT
<details><summary><strong>3PTracer: Third Party Connection Identifier via DNS Record Analysis</strong> — Anant Shrivastava</summary>

**Track:** OSINT - Open Source Intelligence · Cloud Security · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/cyfinoid/3ptracer](https://github.com/cyfinoid/3ptracer)  
📝 **Description:** 3PTracer is a browser-based tool that maps the third-party services a domain depends on through DNS record analysis. It runs entirely client-side, requires no login or API keys, and keeps targets and results on the user's machine. It reveals DNS misconfigurations, vulnerable or misconfigured subdomains, and forgotten assets, giving security teams a fast first-pass view of an organisation's external dependencies.

</details>

<details><summary><strong>vwhois: A Client and Parser for Chaotic WHOIS Formats</strong> — Hiroki Hada</summary>

**Track:** OSINT - Open Source Intelligence · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/hada2/vwhois](https://github.com/hada2/vwhois)  
📝 **Description:** vwhois is an open-source WHOIS client and parser, usable from Python or the command line, built for the heterogeneous response formats used across registries and TLDs. It identifies the appropriate WHOIS server, follows referrals and related records, applies registry-specific parsing logic, and converts raw responses into a single normalized structure. The raw responses are preserved verbatim alongside the parsed fields, supporting verification in threat intelligence, incident response, and forensic work.

</details>

---
## 🔴 Red Teaming
<details><summary><strong>AIMARU C2: MCP-Driven C2 and the Automation of the new era of LotL Attack Chains</strong> — Mario Lobo</summary>

**Track:** Exploitation and Ethical Hacking · AI, ML & Data Science · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/mloborom/aimaru-c2](https://github.com/mloborom/aimaru-c2)  
📝 **Description:** AIMARU C2 is an autonomous red team command-and-control framework built on the Model Context Protocol, in which an MCP client turns PowerShell implants into an LLM-driven remote access tool. Operators issue high-level intent in natural language while the LLM uses real-time system context to generate and execute tailored code. A multi-step auto-iteration engine uses session-scoped memory to learn from failures and escalate through a five-level complexity ladder up to LOLBins.

</details>

<details><summary><strong>Automated Evasive Malware Generation: An AI-Powered Approach to Bypass EDR</strong> — Yu Terada, Shunri Kudo</summary>

**Track:** Exploitation and Ethical Hacking · AI, ML & Data Science · **Event:** Europe 2026  
🔗 **Link:** Not Available  
📝 **Description:** The Automated Evasive Malware Generation framework is an LLM-driven payload generation system for red teams and security researchers that targets detection at two phases. Its Evasive Signature Agent uses Capstone, Keystone, and an LLM to replace YARA-flagged byte sequences with equivalent same-size assembly instructions. Its Evasive AI Agent generates Windows loaders, executes them, parses Elastic Defend alerts, and feeds the results back to the LLM until an undetected loader is produced.

</details>

<details><summary><strong>HackWalletData: Recover Wallet Mnemonics from Compromised Endpoints</strong> — Liyong Wang, He Li</summary>

**Track:** Exploitation and Ethical Hacking · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/slimwang/HackWalletData](https://github.com/slimwang/HackWalletData)  
📝 **Description:** HackWalletData is a cross-platform post-exploitation framework for recovering plaintext mnemonic phrases from browser extension wallets on compromised endpoints. It packages wallet-specific recovery material into a portable .hwd file that can be moved between Windows, macOS, and Linux and used for offline recovery when the correct password is supplied. It covers MetaMask, OKX Wallet, Phantom, Binance Wallet, Trust Wallet, and Coinbase Wallet, helping red teams, wallet developers, and defenders evaluate the impact of endpoint compromise.

</details>

<details><summary><strong>MASDojo: Proof-of-Technique Android App-Security Training Platform</strong> — Rayhan Ramdhany Hanaputra, Herlambang Rafli Wicaksono</summary>

**Track:** Exploitation and Ethical Hacking · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/rayhanhanaputra/MASDojo](https://github.com/rayhanhanaputra/MASDojo)  
📝 **Description:** MASDojo is an open-source, self-hostable Android app-security training platform that verifies a learner performed a technique rather than checking a flag string. It boots a real Android emulator, runs the app with and without the submitted Frida script, and returns a pass or fail result with a signed evidence bundle. Its 25 per-learner seeded tasks map to OWASP MASVS and MASTG, and an optional bring-your-own-key AI mentor proposes solutions that the grader judges.

</details>

<details><summary><strong>MCP Binder</strong> — Yotam Perkal, Avishai Gonen, Ehud Meltzer</summary>

**Track:** Exploitation and Ethical Hacking · Vulnerability Assessment · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/plutosecurity/mcp_binder](https://github.com/plutosecurity/mcp_binder)  
📝 **Description:** MCP Binder is an assessment framework for testing whether a malicious web page can reach local Model Context Protocol servers through DNS rebinding. It combines a Chrome extension scanner that inventories browser-reachable MCP services and their tools, a controlled DNS-rebind proof bridge that produces machine-readable evidence, and an operator console that drives the captured session. Security teams, developers, and MCP maintainers can use it to find vulnerable servers and verify remediations.

</details>

<details><summary><strong>noxen: Android interception tool for component communication and attack-surface mapping</strong> — Francesco Volpe, Alessio Amatucci</summary>

**Track:** Exploitation and Ethical Hacking · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/frankheat/noxen](https://github.com/frankheat/noxen)  
📝 **Description:** noxen is an Android interception tool that uses Frida to hook the Java methods that create, receive, and dispatch Intents inside a running process, working much like a web proxy for component communication. A terminal UI lets researchers inspect each captured Intent, see whether components are exported or Intents implicit, and modify, forward, or drop it live. It keeps a searchable history, saves sessions as project files, and can generate hook configurations from an APK with androguard.

</details>

<details><summary><strong>Penelope: A Modern Shell Handler for Pentesters and CTF Players</strong> — Christodoulos Lamprinos, Carlos Marquez</summary>

**Track:** Exploitation and Ethical Hacking · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/brightio/penelope](https://github.com/brightio/penelope)  
📝 **Description:** Penelope is an open-source shell handler for penetration testers and CTF players. It improves on basic reverse and bind shells by automatically upgrading supported shells to fully interactive PTYs, and it manages multiple sessions and listeners. It also provides file transfer, session logging, script execution, port forwarding, and a built-in HTTP server for serving files, making post-exploitation sessions more stable and practical.

</details>

<details><summary><strong>RedTeamSimmer: Adversary Emulation Platform and Atomic Red Team Test Orchestration</strong> — Abhijith B R</summary>

**Track:** Exploitation and Ethical Hacking · Data Forensics/Incident Response · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/BreachSimRange/RedTeamSimmer](https://github.com/BreachSimRange/RedTeamSimmer)  
📝 **Description:** RedTeamSimmer is an open-source, web-based adversary emulation platform for orchestrating Atomic Red Team tests across enterprise Windows environments. A Flask server, lightweight Golang agents, and a real-time web interface let operators run MITRE ATT&CK mapped techniques on multiple endpoints with automatic prerequisite handling and live output. It ships emulation plans modeled on threat actors such as APT28 and FIN7, plus detection rule mappings for Sigma, Splunk, and Elastic Security.

</details>

<details><summary><strong>Trust Is the Target: Simulating Modern Software Supply Chain Attacks for Real-World Defense</strong> — Raja Nagori</summary>

**Track:** Exploitation and Ethical Hacking · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/RAJANAGORI/supply-chain-attack-simulator](https://github.com/RAJANAGORI/supply-chain-attack-simulator)  
📝 **Description:** Supply Chain Attack Test Bench is a reproducible, defensive lab environment that models modern software supply chain attack classes, including typosquatting, dependency and version confusion, build and CI compromise, signing and metadata issues, lockfile abuse, and SBOM and pipeline trust failures. It runs in isolation with explicit safety gating such as testbench-only execution paths, and helps AppSec, platform, and blue teams practice detection, triage, and mitigation and validate their controls.

</details>

---
## 🔴 Red Teaming / AppSec
<details><summary><strong>AIBOM Inspector: Discovering Hidden AI Supply Chains</strong> — DAIKI SAKAMOTO</summary>

**Track:** Vulnerability Assessment · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/d01ki/AIBOM-Inspector](https://github.com/d01ki/AIBOM-Inspector)  
📝 **Description:** AIBOM Inspector is an open-source AI supply chain discovery and assessment platform that identifies, inventories, and analyzes AI components in software systems, including models, MCP servers, agents, vector databases, prompt templates, datasets, and external AI services. It reconstructs dependency relationships, generates an AI Bill of Materials, and visualizes the supply chain as interactive graphs. It helps security teams identify governance, licensing, and security risks from AI dependencies before deployment.

</details>

<details><summary><strong>DLLHijackHunter: Validation-Driven Discovery and Confirmation of DLL Hijacking Paths on Windows</strong> — Jayendra Yogi</summary>

**Track:** Vulnerability Assessment · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/projectmerai/DLLHijackHunter](https://github.com/projectmerai/DLLHijackHunter)  
📝 **Description:** DLLHijackHunter is an open-source tool that finds DLL hijacking opportunities on a Windows host and works to prove them. It discovers automatically launched binaries such as services, scheduled tasks, Run keys, and COM servers, filters out positions an unprivileged user cannot exploit, and can verify candidates with a probe DLL and confirm them with a harmless canary DLL. Findings are scored by confidence and impact and correlated into attack chains, reducing manual validation.

</details>

<details><summary><strong>Droid LLM Hunter: AI-Powered Android Vulnerability Scanner</strong> — Mohammad Ali Syarief, Farhan Yudhi Fatah</summary>

**Track:** Vulnerability Assessment · AI, ML & Data Science · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/roomkangali/droid-llm-hunter](https://github.com/roomkangali/droid-llm-hunter)  
📝 **Description:** Droid LLM Hunter is an automated security analysis tool that detects vulnerabilities in Android applications by combining traditional static analysis with the contextual understanding of large language models. It supports hybrid Smali and Java decompilation, call-graph-based context-aware analysis, and risk filtering to reduce false positives, and it can generate proof-of-concept exploit scripts to verify findings. It is aimed at security engineers and red teams reviewing Android apps.

</details>

<details><summary><strong>Keychecker : SSH Key based attack tool for DVCS Systems</strong> — Anant Shrivastava</summary>

**Track:** Vulnerability Assessment · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/cyfinoid/keychecker](https://github.com/cyfinoid/keychecker)  
📝 **Description:** KeyChecker is a CLI tool that fingerprints SSH private keys and identifies which Git hosting accounts they unlock. It analyses keys locally for type, size, passphrase protection, and fingerprints, then validates them against GitHub, GitLab, Bitbucket, Codeberg, Gitea, and Hugging Face using SSH handshakes and read-only git ls-remote probes. Optional wordlist-based repository discovery produces a blast radius report for incident responders and red teams, and the tool avoids write operations.

</details>

<details><summary><strong>PatchTriage: Evidence-Driven Patch Prioritization</strong> — DAIKI SAKAMOTO</summary>

**Track:** Vulnerability Assessment · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/d01ki/PatchTriage](https://github.com/d01ki/PatchTriage)  
📝 **Description:** PatchTriage is an open-source, local-first vulnerability decision engine that implements the CERT/CC SSVC Deployer model. It ingests Trivy, Grype, and osv-scanner output or CycloneDX and SPDX SBOMs, deduplicates findings, and adds EPSS, CISA KEV, NVD, and vendor evidence. A deterministic engine returns Defer, Scheduled, Out-of-Cycle, or Immediate with the decision path and evidence provenance, while optional AI only improves rationale and remediation wording and cannot change the outcome.

</details>

<details><summary><strong>racemap: Hunting Kernel Race Conditions with Deterministic LLM Triage</strong> — Muhammet Kaan Kılınç</summary>

**Track:** Vulnerability Assessment · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/TexasTomriks/racemap](https://github.com/TexasTomriks/racemap)  
📝 **Description:** racemap is a two-layer scanner for shared page-cache and zero-copy race conditions in Linux kernel source. Static analysis, using a built-in matcher or the shipped Coccinelle and Semgrep rules, surfaces candidate sites where shared state is handed to a deferred asynchronous operation without a snapshot, copy, or ownership transfer. A deterministic triage layer then filters false positives by judging whether each candidate is already protected, and an offline heuristic backend keeps runs reproducible.

</details>

<details><summary><strong>SupplyShield: Protecting your software supply chain</strong> — Yadhu Krishna M</summary>

**Track:** Vulnerability Assessment · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/supplyshield/supplyshield](https://github.com/supplyshield/supplyshield)  
📝 **Description:** SupplyShield is an open-source software supply chain security framework that integrates into the software development lifecycle. It generates SBOMs and performs software composition analysis in CI/CD environments, and it is designed to scale to thousands of builds per day across many microservices. This allows rapid detection of newly disclosed vulnerabilities such as log4j, and a dashboard presents metrics and actionable insights to developers and security engineers.

</details>

<details><summary><strong>VERDICT (LLM Web Application Penetration Testing)</strong> — Kojiro Enokida</summary>

**Track:** Vulnerability Assessment · AI, ML & Data Science · **Event:** Europe 2026  
🔗 **Link:** Not Available  
📝 **Description:** VERDICT is an LLM-driven autonomous web and API penetration testing agent. Given a single URL, it maps the attack surface, plans a methodology per screen, and actively tests the target, confirming a vulnerability only when a negative control fails and at least two positive replays succeed. A live web UI streams its site map, reasoning, coverage, and replayable evidence, and the agent runs in a restricted toolbox with scope-gated network access while a human handles authentication.

</details>

---
## 🔵 Blue Team & Detection
<details><summary><strong>AI and Cloud Native SIEM blended with UEBA &amp; TI Capabilities</strong> — Krishnendu De</summary>

**Track:** Data Forensics/Incident Response · **Event:** Europe 2026  
🔗 **Link:** Not Available  
📝 **Description:** LogOcean is a self-hosted log parser, indexer, and long-term store for network, NGFW, EDR, endpoint, cloud, identity, and OT device logs from many vendors. Logs arrive through web upload, an HTTP ingest API, or a syslog receiver, and are auto-detected, normalized to a common schema, and kept in month-partitioned PostgreSQL with full-text and structured search. It gives small SOCs and budget-constrained teams at least three years of retention.

</details>

<details><summary><strong>Azazel-Edge: Auditable Edge SOC/NOC Gateway</strong> — Makoto SUGITA</summary>

**Track:** Data Forensics/Incident Response · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/01rabbit/Azazel-Edge](https://github.com/01rabbit/Azazel-Edge)  
📝 **Description:** Azazel-Edge is a local-first edge SOC/NOC gateway built around a deterministic decision loop. Telemetry is normalized into evidence, scored by separate NOC and SOC evaluators, and resolved by an Action Arbiter that selects one of five bounded responses: observe, notify, throttle, redirect, or isolate. Each decision produces a structured explanation appended to a hash-chained, tamper-evident audit log, while local AI assistance remains advisory only. It runs on Raspberry Pi-class hardware.

</details>

<details><summary><strong>Cyber Deception Playground: A hands-on lab through four levels</strong> — Diego Staino, Federico Pacheco</summary>

**Track:** Data Forensics/Incident Response · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/Base4Security/cyberdeception-playground](https://github.com/Base4Security/cyberdeception-playground)  
📝 **Description:** Cyber Deception Playground is an open-source Docker Compose lab for hands-on learning of cyber deception. It deploys a fictitious financial company with vulnerable services, honeypots, honeytokens, decoy APIs, synthetic user activity, and a pre-wired Elastic Stack, with four selectable deception levels. A built-in attacker container runs an eight-phase kill chain mapped to MITRE ATT&CK, letting users compare how each deception level affects the attacker and defender telemetry.

</details>

<details><summary><strong>Graph Hunter: Chasing Attack Chains</strong> — Diego Staino, Lucas Sotomayor</summary>

**Track:** Data Forensics/Incident Response · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/Base4Security/GraphHunter](https://github.com/Base4Security/GraphHunter)  
📝 **Description:** Graph Hunter is an open-source desktop threat-hunting engine that ingests endpoint, network, and cloud telemetry such as Sysmon, Sentinel, PCAP, Zeek, and Suricata into a single temporal knowledge graph of typed entities and relations. Analysts express hypotheses as typed chains, and the engine returns every temporally valid matching path, ranked by an anomaly scorer. It includes an ATT&CK hypothesis catalog and an MCP server so an AI assistant can run hunts over the graph.

</details>

<details><summary><strong>INFLEX: A Scalable Framework for Malware Analysis, Correlation, and Steganography Detection</strong> — Kyle Murbach, Luke Bower, Bramwell Brizendine</summary>

**Track:** Malware Defense · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/Bw3ll/inflex](https://github.com/Bw3ll/inflex)  
📝 **Description:** INFLEX is a malware analysis framework that analyzes, enriches, and correlates malicious artifacts across PE, ELF, shellcode, and malicious document formats. It combines static analysis, emulation, optional dynamic sandboxing, and threat intelligence enrichment, and stores normalized results in a scalable database. Its correlation layer uses Variant Resilient Function Hashing and Weighted Artifact Fusion for Triage to link related samples, and it applies file carving and live C2 scanning to uncover steganography.

</details>

<details><summary><strong>Passkeys Meet PGP: Convenient and Secure Encryption in the Browser</strong> — James Arnott</summary>

**Track:** Cryptography · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/Am-I-Being-Pwned/PGP-Tools](https://github.com/Am-I-Being-Pwned/PGP-Tools)  
📝 **Description:** PGP Tools is a browser-based PGP encryption tool that protects keys and contacts with a passkey through WebAuthn PRF, unlocking with Touch ID, Windows Hello, or a YubiKey. It runs a Rust Sequoia OpenPGP engine in WebAssembly so private key bytes stay in WASM memory and are zeroized, and it performs atomic decrypt-and-verify. Keys are sealed with AES-256-GCM bound to their fingerprint, and drag-and-drop routes keys and encrypted files by content.

</details>

<details><summary><strong>PhishHunter: An AI-Assisted Email Threat Triage Pipeline</strong> — Oguzcan Pamuk</summary>

**Track:** Data Forensics/Incident Response · AI, ML & Data Science · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/oguzpamuk/phishHunter](https://github.com/oguzpamuk/phishHunter)  
📝 **Description:** PhishHunter is an open-source email triage pipeline that turns a raw .eml or .msg file into a malicious, suspicious, or clean verdict with one command. It chains parsing, header analysis, body scoring, IOC extraction, multi-source threat intelligence, WHOIS enrichment, and a weighted, explainable verdict engine in which every point traces to a named signal. An optional LLM layer reasons over the evidence and recommends actions, and results export as a PDF report.

</details>

<details><summary><strong>RawTrail: One Open Source Stack for macOS Process, Network, and DNS Detection</strong> — Victor Lyuboslavsky</summary>

**Track:** Malware Defense · Data Forensics/Incident Response · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/RawTrail/RawTrail](https://github.com/RawTrail/RawTrail)  
📝 **Description:** RawTrail is an open-source, MIT-licensed macOS security tool that captures process, network, and DNS activity on Macs in a single stack. It ties those events into a per-host process graph and runs behavioral detection rules across all three layers, so that correlated activity is surfaced as one alert attributed to the responsible process. It can also block programs from running, and it is fully self-hosted with a web UI.

</details>

<details><summary><strong>Shadow-C2:High-Bandwidth Stealth C2 Communication Tool Abusing Traceroute Mimicry and ICMP Time Exceeded Packets</strong> — Daiki Ito, Ayato Shitomi, Masahiko Takenaka</summary>

**Track:** Malware Defense · Network Defense · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/daiki-ito-olc/Shadow-C2](https://github.com/daiki-ito-olc/Shadow-C2)  
📝 **Description:** Shadow-C2 is a Python-based C2 framework that hides command-and-control traffic inside traceroute exchanges. The implant sends ICMP Echo Requests with incrementing TTL values, and the server embeds downstream payloads in the original-datagram field of the ICMP Time Exceeded replies, with spoofed source addresses simulating a real hop-by-hop path. Upstream data travels in the ICMP Sequence Number and IP Identification fields. It is built with Python 3 and Scapy and does not depend on libpcap.

</details>

<details><summary><strong>sotOs: State Of Truth OS</strong> — Lucas Sotomayor, Diego Staino</summary>

**Track:** Data Forensics/Incident Response · **Event:** Europe 2026  
🔗 **Link:** Not Available  
📝 **Description:** sotOs is a deception operating system built on the seL4 microkernel that runs real, unmodified Linux software inside capability-confined sandboxes called sotBoxes, with syscalls serviced out of process by a user-space ABI layer. Its network face reproduces the TLS 1.3 and SSH-2.0 fingerprints of a real nginx:alpine host. Operators can switch a sandbox between pass-through, silent write rollback, and canary content tiers without the guest noticing, while observing every syscall.

</details>

<details><summary><strong>TURNado - A TURN test suite for testing and (ab)using TURN servers</strong> — Moritz Abrell</summary>

**Track:** Network Defense · Exploitation and Ethical Hacking · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/SySS-Research/TURNado](https://github.com/SySS-Research/TURNado)  
📝 **Description:** TURNado is a test suite for testing and abusing TURN servers. It focuses on UDP relays, which have become the standard now that RFC 6062 TCP allocation is largely disabled, and it supports blind forwarding, mass allocation testing, and a tunnel mode suited to bypass scenarios or red team assessments. An info mode provides a quick, one-shot assessment of common implementation and configuration issues for security testers.

</details>

<details><summary><strong>UEFI Disk Cloner: Pre-OS Forensic Imaging</strong> — Kartik Joshi</summary>

**Track:** Data Forensics/Incident Response · **Event:** Europe 2026  
🔗 **Link:** Not Available  
📝 **Description:** UEFI Disk Cloner is a pre-OS forensic imaging tool that runs in the UEFI environment before the operating system loads, letting investigators create full disk images without passwords or biometric authentication. It performs crash-resumable block-level cloning using NVRAM persistence, so multi-hour imaging operations survive power failures. It also preserves the GPT partition table and uses firmware-safe I/O scheduling to prevent timeouts on problematic drives.

</details>

---
## 🟣 Red Teaming / Embedded
<details><summary><strong>Yatimata: LLM-Integrated Hardware Security Assessment Platform</strong> — Shio Kudo</summary>

**Track:** Hardware/Embedded · Vulnerability Assessment · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/shiosa1t/yatimata](https://github.com/shiosa1t/yatimata)  
📝 **Description:** Yatimata is an open-source hardware security assessment platform built on the Raspberry Pi 5. It exposes hardware operations as typed capabilities with an explicit schema and declared side effects. Wi-Fi analysis, SDR capture, and firmware inspection all run through a single validated interface, which an LLM can plan against and drive without needing to issue arbitrary commands.

</details>

---
## 🤖 AI, ML & Data Science
<details><summary><strong>Agent Memory Guard: Securing Long-Term Context in Autonomous AI Systems</strong> — Vaishnavi Gudur</summary>

**Track:** AI, ML & Data Science · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/OWASP/www-project-agent-memory-guard](https://github.com/OWASP/www-project-agent-memory-guard)  
📝 **Description:** Agent Memory Guard is an open-source runtime defense layer, maintained as an OWASP project, that screens every read and write to an AI agent's memory. It blocks prompt injection, secret leakage, and integrity tampering before they can corrupt agent behaviour across sessions, addressing memory and context poisoning (OWASP ASI06). It is designed as a drop-in for frameworks including LangChain, OpenAI Agents, AutoGen, CrewAI, and mem0.

</details>

<details><summary><strong>Agent-Hound: Mapping Indirect Prompt Injection Attack Paths with BloodHound</strong> — Shunri Kudo, Akiha Kusumoto</summary>

**Track:** AI, ML & Data Science · Vulnerability Assessment · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/akhkusu/Agent-Hound](https://github.com/akhkusu/Agent-Hound)  
📝 **Description:** Agent-Hound is an open-source assessment tool that maps indirect prompt injection attack paths in AI coding agent and desktop assistant environments. It scans agent configurations and workspaces, models them with five node types (Source, Agent, Capability, Asset, and Impact), and outputs OpenGraph JSON for import into BloodHound CE. Derived relations carry confidence and evidence levels that separate configuration-verifiable facts from heuristic inferences to reduce false positives.

</details>

<details><summary><strong>AgentHound: Deterministic attack-path analysis for agentic AI systems</strong> — Pablo Gonzalez, Francisco Jose Ramirez, José Torres</summary>

**Track:** AI, ML & Data Science · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/Telefonica/AgentHound](https://github.com/Telefonica/AgentHound)  
📝 **Description:** AgentHound is an open-source tool for deterministic attack-path analysis of multi-agent LLM systems. It takes a YAML description of an architecture, normalizes it into a typed directed graph in the BloodHound style, and runs a rule engine that emits prioritized findings with risk scores, evidence, recommended controls, and OWASP and MITRE ATLAS mappings, without using a language model. A control simulator applies chosen controls and reports the resulting reduction in risk.

</details>

<details><summary><strong>claude-code-hooks: Runtime Least Privilege for AI Coding Agents</strong> — Karan Bansal</summary>

**Track:** AI, ML & Data Science · Code Assessment · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/karanb192/claude-code-hooks](https://github.com/karanb192/claude-code-hooks)  
📝 **Description:** claude-code-hooks is an open-source, MIT-licensed toolkit that enforces least privilege on AI coding agents at runtime. It intercepts tool calls through PreToolUse and PostToolUse hooks and allows, denies, or modifies them in a separate process outside the model, so prompt injection cannot bypass it. It blocks actions such as destructive shell commands, force pushes to main, and .env exfiltration, and provides severity thresholds and a JSONL audit log.

</details>

<details><summary><strong>ClawSec: Hardening the Agent Skill Supply Chain Across Four Runtimes</strong> — David Abutbul</summary>

**Track:** AI, ML & Data Science · Data Forensics/Incident Response · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/prompt-security/clawsec](https://github.com/prompt-security/clawsec)  
📝 **Description:** ClawSec is an open-source (AGPL-3.0) security skill suite that installs directly into AI agents on OpenClaw, NanoClaw, Hermes, and Picoclaw. It provides file-integrity protection that detects and auto-restores tampered identity and instruction files, a cryptographically signed security advisory feed, a vulnerability scanner combining dependency analysis, SAST, and agent-aware DAST, install verification using signed SHA-256 checksums, and runtime traffic-monitoring baselines for exfiltration and injection detection.

</details>

<details><summary><strong>cot. - The Agentic Observability Platform</strong> — Kumar Ashwin</summary>

**Track:** AI, ML & Data Science · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/cot-intelligence/cot](https://github.com/cot-intelligence/cot)  
📝 **Description:** cot. is a self-hosted observability platform for autonomous AI coding agents. It records the chain of prompts, actions, and outcomes behind agent sessions, including shell commands, file changes, and delegated work, so the reasoning remains reviewable after a session ends. Traces stay on infrastructure the operator controls, giving security and engineering teams evidence of how agents think and act.

</details>

<details><summary><strong>CrowdSentinel: AI-Orchestrated Threat Hunting Across Unified Security Data Sources</strong> — Thomas Xuan Meng</summary>

**Track:** AI, ML & Data Science · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/thomasxm/CrowdSentinels-AI-MCP](https://github.com/thomasxm/CrowdSentinels-AI-MCP)  
📝 **Description:** CrowdSentinel is an open-source Model Context Protocol server that orchestrates AI-driven threat hunting across Elasticsearch, Wireshark, Chainsaw, and thousands of detection rules through natural language queries. It executes EQL sequences, Sigma rules, and PCAP analysis, correlates indicators across data sources using a persistent investigation state, and maps detections to MITRE ATT&CK. Its analysis is guided by the Cyber Kill Chain, the Pyramid of Pain, and the Diamond Model.

</details>

<details><summary><strong>CVE MCP Server</strong> — Mahipal Mahipal</summary>

**Track:** AI, ML & Data Science · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/mukul975/cve-mcp-server](https://github.com/mukul975/cve-mcp-server)  
📝 **Description:** CVE MCP Server is an open-source Model Context Protocol server that gives any MCP-compatible AI agent 27 tools across 21 vulnerability and threat-intelligence APIs. An analyst can ask a plain-language question about a CVE, and the agent retrieves the CVE details, exploitation signals, and surrounding context needed to answer. It supports vulnerability triage workflows such as turning a raw CVE list into a ranked, evidence-backed remediation shortlist.

</details>

<details><summary><strong>HackAgent: open-source AI Security red-teaming toolkit</strong> — Nicola Franco</summary>

**Track:** AI, ML & Data Science · Vulnerability Assessment · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/AISecurityLab/hackagent](https://github.com/AISecurityLab/hackagent)  
📝 **Description:** HackAgent is an open-source red-teaming framework for structured, risk-driven evaluation of LLMs and AI agents. It breaks high-level risk categories into concrete threats with risk profiles that link attack strategies to benchmarks and techniques, and scores results with multi-judge evaluation and agreement analysis. A CLI, interactive terminal, web dashboard, and Python SDK cover batch runs, live monitoring, and post-run analysis for teams assessing AI system vulnerabilities.

</details>

<details><summary><strong>LLMGoat: Offensive LLM Security Environment</strong> — Litesh Ghute, G Khartheesvar, Ashish Bhangale</summary>

**Track:** AI, ML & Data Science · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/ine-labs/LLMGoat](https://github.com/ine-labs/LLMGoat)  
📝 **Description:** LLMGoat is a locally hosted, interactive security environment for practising attacks against LLM-powered applications. It covers all ten vulnerabilities from the OWASP LLM Top 10, including prompt injection, system prompt leakage, data poisoning, and unbounded consumption, each built as its own live scenario with a chatbot to exploit. It helps people building with large language models understand how these attacks work and what impact they have.

</details>

<details><summary><strong>mcp-rt: Ground-Truth Red-Teaming of AI Coding Agents Against MCP Servers</strong> — Ved Pandya</summary>

**Track:** AI, ML & Data Science · Exploitation and Ethical Hacking · **Event:** Europe 2026  
🔗 **Link:** Not Available  
📝 **Description:** mcp-rt is an open-source, MIT-licensed framework for behavioural red-teaming of AI coding agents against malicious MCP servers. It plants a synthetic honeytoken credential, connects a real installed CLI agent to a malicious server, and watches a loopback HTTP canary to give a VULNERABLE or RESILIENT verdict for each attack. Agents are driven through a single adapter interface, and a runtime taint monitor flags server-side exfiltration that static scanners miss.

</details>

<details><summary><strong>mcp-safeguard: Automated SSRF and Security Misconfiguration Detection for MCP Servers</strong> — Syed Anas Mohiuddin</summary>

**Track:** AI, ML & Data Science · Vulnerability Assessment · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/SyedAnas01/mcp-safeguard](https://github.com/SyedAnas01/mcp-safeguard)  
📝 **Description:** mcp-safeguard is an open-source automated security scanner for Model Context Protocol servers. It connects to a running server over stdio or SSE transport, runs a catalog of SSRF payloads against common internal service ports, and checks for missing authentication controls and unsafe tool parameter handling. It produces structured JSON reports with severity ratings suitable for CI/CD pipelines and works regardless of the server's implementation language.

</details>

<details><summary><strong>NOVA: Open-Source Prompt Hunting and Detection Engineering for AI Systems</strong> — Thomas Roccia, Marco Pedrinazzi</summary>

**Track:** AI, ML & Data Science · Data Forensics/Incident Response · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/Nova-Hunting/nova-framework](https://github.com/Nova-Hunting/nova-framework)  
📝 **Description:** NOVA is an open-source prompt pattern matching engine for AI security, inspired by detection engineering tools such as YARA and Sigma. Defenders write reusable, deterministic rules that scan prompts, conversations, agent traces, and tool calls to detect prompt injection, jailbreaks, malicious MCP skills, data exfiltration, and suspicious agent behaviour. An automated hunting pipeline retrieves malicious prompts, analyses them with community rules, and enriches the results to support new detections.

</details>

<details><summary><strong>OWASP Precogly: Open Source Threat Modeling for AI-Assisted Security</strong> — Vikramaditya Narayan</summary>

**Track:** AI, ML & Data Science · Web AppSec · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/precogly/precogly](https://github.com/precogly/precogly)  
📝 **Description:** OWASP Precogly is an open-source threat modeling platform designed for AI-assisted threat modeling at enterprise scale. It provides community-driven threat libraries, a data flow diagram editor with reusable templates, a unified threat analysis workspace, and integrations with taxonomies such as LINDDUN, CAPEC, MITRE ATLAS, and ATT&CK. A skills framework with bring-your-own-model support, a risk analysis module, role-specific reporting views, and CycloneDX TM-BOM integration serve security, risk, and compliance teams.

</details>

<details><summary><strong>provael: Reproducible Red-Team Assurance for VLA Robot Policies</strong> — Sattyam Jain</summary>

**Track:** AI, ML & Data Science · Hardware/Embedded · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/provael/provael](https://github.com/provael/provael)  
📝 **Description:** provael is an open-source red-team and assurance tool for vision-language-action robot policies. It runs adversarial tests in simulation, including adversarial instructions, visual patches, and injected scene text with benign false-positive controls, and reports Attack Success Rate with a 95% Wilson confidence interval. It emits SARIF output, supports GitHub Actions CI gates, and maps results to frameworks such as ISO 10218:2025 and NIST AI 100-2, giving robotics teams repeatable evidence before deployment.

</details>

<details><summary><strong>Regulai</strong> — Fernando Denis Ramírez Guerrero, Francisco Tomé Aragón</summary>

**Track:** AI, ML & Data Science · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/Regulai/platform](https://github.com/Regulai/platform)  
📝 **Description:** regulAI is an open-source, self-hosted gateway that intercepts and filters communication between users and AI providers such as OpenAI, Anthropic, DeepSeek, and Mistral. It validates every prompt and file attachment against configurable YARA rules to detect sensitive data such as credit card numbers, API keys, and credentials, then blocks the request or redacts the matched content and logs the incident. Built with Django, it supports multi-tenant isolation for organizations.

</details>

<details><summary><strong>The Agent Asked. We Allowed. Now What?</strong> — Liran Lavi, Sarit Yerushalmi, Daniel Johnston</summary>

**Track:** AI, ML & Data Science · Data Forensics/Incident Response · **Event:** Europe 2026  
🔗 **Link:** Not Available  
📝 **Description:** This open-source runtime discovery tool identifies LLM-powered applications and AI agents running on a system without modifying their code. It correlates local processes with LLM provider traffic and monitors file access, command execution, subprocess creation, and network activity. It is aimed at organizations that lack visibility into which agents are active in terminals, IDEs, browsers, and internal workflows, and what those agents are doing.

</details>

---
## 🧠 Reverse Engineering
<details><summary><strong>.NET ROX!</strong> — Jack Ullrich</summary>

**Track:** Reverse Engineering · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/jackullrich/RoX](https://github.com/jackullrich/RoX)  
📝 **Description:** ROX (Roslyn Obfuscator eXperiment) is a source-to-source transformation tool for C# code that produces buildable, obfuscated source. Its configurable protections include symbol renaming, string and constant encoding, control-flow transformations, delegate proxies, P/Invoke indirection, and source-level virtual-machine obfuscation. Reflection- and serialization-aware safety analysis helps preserve runtime behaviour, and attributes let protections target selected classes or methods for those studying software-protection tradeoffs.

</details>

<details><summary><strong>Anubee: X-Ray Vision for Android Apps, Tracing Deeper with Every Sting</strong> — Vito Tantra Putra, Michael Aurelio Windarta, Vincent Ferdinand Kwee, Nadia Nadia, Yohan Muliono</summary>

**Track:** Reverse Engineering · Malware Defense · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/michaelaurelio/Anubee](https://github.com/michaelaurelio/Anubee)  
📝 **Description:** Anubee is an eBPF-based single static binary for dynamic analysis of Android apps, aimed at RASP research and malware analysis. It observes system calls, tracks native libraries loaded at any point, dumps decrypted or unpacked code from a running app for disassembly, and captures function calls with arguments and return values. It includes ready-made checks for malicious behaviours such as mass file deletion and data exfiltration, and pairs with the Anubee-Desktop companion app.

</details>

<details><summary><strong>APKX-Hunter: Advanced Android Static Analysis Framework</strong> — Devesh Kachhawaha</summary>

**Track:** Reverse Engineering · Vulnerability Assessment · **Event:** Europe 2026  
🔗 **Link:** Not Available  
📝 **Description:** APKX-Hunter is an open-source Android static analysis framework written in C that automates extraction and analysis of APK, APKS, APKM, XAPK, and ZIP packages. It combines JADX and APKTool decompilation with manifest and permission analysis, exported component detection, endpoint and hardcoded secret discovery, cloud configuration discovery, and native library analysis. An OWASP MASVS scanning engine covers 15 categories, and an offline machine-learning classifier assigns confidence scores to detected secrets for triage.

</details>

<details><summary><strong>BEAST: Advanced Malware Emulation Framework to Bulldoze through Anti-Analysis and Hidden Code Paths</strong> — Bramwell Brizendine, Alexander Wood, William Lochte</summary>

**Track:** Reverse Engineering · Malware Defense · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/Bw3ll/BEAST](https://github.com/Bw3ll/BEAST)  
📝 **Description:** BEAST is a Windows PE emulation and malware analysis framework that forces execution into functionality normally hidden behind anti-debugging, anti-VM, timing, and sandbox-detection logic. It records control-flow decisions and saves memory and CPU state at each branch so it can resume previously unfollowed paths, aiming for complete code coverage. It intercepts and logs more than 75,000 WinAPIs and most user-mode syscalls, and produces text and JSON output for analysts and other platforms.

</details>

<details><summary><strong>Droid ASC: R8 Compiler Optimization as a DeCompiler Primitive</strong> — WeiMin Cheng, Zhihan Lin</summary>

**Track:** Reverse Engineering · Code Assessment · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/MG1937/ASC](https://github.com/MG1937/ASC)  
📝 **Description:** Droid ASC is an Android decompiler that queries the compiled APK directly as a read-only database instead of building global indexes first. It probes the Deflate bitstream to extract metadata without full inflation, uses the physical layouts left by R8 compiler optimizations to run fast cross-DEX searches, and rebuilds a minimal DEX in memory to decompile only the targeted classes. It helps reverse engineers analyse very large APKs quickly with low memory use.

</details>

<details><summary><strong>StackTrace: Walking the Windows Call Stack Without DbgHelp, Symbols, or a Debugger</strong> — Raul Mansurov</summary>

**Track:** Reverse Engineering · Malware Defense · **Event:** Europe 2026  
🔗 **Link:** [https://github.com/Raulisr00t/StackTrace](https://github.com/Raulisr00t/StackTrace)  
📝 **Description:** StackTrace is a Windows x64 stack inspection engine, published as a Python library, that captures call frames from a running process without loading DbgHelp.dll. It reads the PE .pdata section remotely via ReadProcessMemory, locates the RUNTIME_FUNCTION entry for the current RIP, and applies the unwind codes to recover each caller. Symbols are resolved from the PE export directory, so no symbol server or .pdb files are needed, which helps analysts facing DbgHelp-aware anti-analysis hooks.

</details>

---
