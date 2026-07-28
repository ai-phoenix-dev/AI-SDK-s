# AI Development Glossary

<img src="../Anthropic/logo.png" style="width:120px; float:right; margin:0 0 12px 12px;" alt="AI Phoenix logo"/>

| | |
|---|---|
| **Organisation** | AI Phoenix Ltd |
| **Author** | AI Phoenix Learning Team |
| **Last updated** | 3 June 2026 |
| **Status** | Active |

> A reference glossary of key terms across AI-native development, large language models, agentic systems, security, and the modern software development lifecycle. Terms are provider-agnostic and apply across the full `AI-SDK-s` knowledge base. For practical code examples of these concepts, see [`AI-Development-Cheat-Sheet.md`](./AI-Development-Cheat-Sheet.md).

<!-- LICENSE: Apache License 2.0 — see /LICENSE -->
<!-- COPYRIGHT: Copyright 2026 AI Phoenix Ltd (Warrick Dixon) -->
<!--
  ATTRIBUTION: This file has been modified from source material.
  Portions of the entries in this glossary are derived from the
  "Glossary: Agentic AI and Vibe Coding" lab reading in the
  IBM AI Developer Professional Certificate (Coursera), licensed
  under the Apache License, Version 2.0.
  Changes made: entries reformatted to Markdown; British English
  spelling applied; definitions expanded or condensed for consistency;
  original entries by AI Phoenix Ltd integrated throughout.
  See /NOTICE for full attribution details.
-->

---

## Table of Contents

- [A](#a)
- [B](#b)
- [C](#c)
- [D](#d)
- [E](#e)
- [F](#f)
- [G](#g)
- [H](#h)
- [I](#i)
- [J](#j)
- [L](#l)
- [M](#m)
- [N](#n)
- [O](#o)
- [P](#p)
- [Q](#q)
- [R](#r)
- [S](#s)
- [T](#t)
- [U](#u)
- [V](#v)

---

## A

**Action selection**
The process by which an agent chooses its next action based on current state, goals, and available tools.

**Actions**
Operations an agent performs to affect its environment, such as querying an API, writing to a file, or transforming data.

**Agentic capabilities**
Large language model (LLM) features that enable tool use, function calling, web search, and autonomous task execution.

**Agentic decision-making**
When a large language model autonomously chooses which retrieval and usage steps to perform, rather than following a fixed workflow.

**Agentic retrieval-augmented generation (RAG)**
An enhanced form of RAG where the LLM acts as an agent — dynamically selecting retrieval strategies, data sources, and follow-up actions rather than executing a single fixed retrieval step.

**Agent loop**
The repeating cycle of observe → reason → act → evaluate that governs how an agent operates over multiple steps.

**Agent mode**
A mode in which an AI tool autonomously plans and applies changes across multiple files or systems, rather than responding to a single prompt.

**AI agent**
A system using LLMs and tools to execute multi-step workflows autonomously.

**AI as a multiplier**
The concept that AI amplifies developer abilities by reducing repetitive work, allowing engineers to focus on higher-order problem solving.

**AI Bill of Materials (AI BoM)**
A structured list that identifies all AI-related components and dependencies in the development pipeline, enabling traceability and governance.

**AI bug detection**
An AI process that identifies and proposes fixes for code issues based on patterns and runtime behaviour.

**AI code generation platforms**
Tools such as Copilot, Codex, and Devin that translate natural language to code. See [`Dev-Tools/Code-Generation-Platforms.md`](./Dev-Tools/Code-Generation-Platforms.md).

**AI coding assistant**
A tool that uses artificial intelligence to help developers write, understand, review, and debug code through suggestions, completions, and conversational interaction.

**AI for API testing**
Tools that auto-generate API tests from OpenAPI specs or live traffic, ensuring endpoints behave as specified without manual test authoring.

**AI-generated code vulnerabilities**
Security flaws systematically present in AI-produced code, including missing input validation, hardcoded credentials, absent authentication, and unsanitised output. Arise because AI models optimise for functional correctness rather than security, and replicate insecure patterns present in their training data.

**AI governance**
Compliance and transparency practices for responsible AI model use, covering accountability, auditability, and adherence to regulatory requirements.

**AI pair programming**
Real-time coding assistance provided by AI tools such as GitHub Copilot and CodeWhisperer.

**AI security gap**
The critical vulnerability created by the mismatch between the rapid speed of AI-assisted code generation and the relatively slower pace of traditional security checks. This gap represents a failure to maintain practices that prove AI systems operate fairly, safely, and responsibly.

**AI system**
Any software system that uses AI models — including LLMs, vision models, or ML systems — to perform tasks such as classification, generation, prediction, or automation.

**AI-assisted code generation**
Tools such as Copilot, Cursor, and Windsurf that generate code or refactor existing code based on natural-language prompts and project context.

**AI-assisted debugging**
Using AI tools to analyse code, detect issues, and recommend fixes, reducing the time developers spend tracing errors manually.

**AI-assisted development security**
Securing AI-powered developer workflows and the code produced by AI tooling, including scanning for vulnerabilities introduced by generated code.

**AI-augmented development workflow**
A workflow using AI tools across planning, coding, testing, debugging, and documentation to accelerate delivery at every stage.

**AI-driven CI/CD**
Using AI to auto-generate tests, optimise code, and predict deployment risks within CI/CD workflows, reducing manual intervention in the pipeline.

**AI-driven specification generation**
Producing architecture decisions and requirement clarifications from natural language inputs, bridging the gap between business intent and technical design.

**AI-enabled CI/CD tools**
CI/CD tools enhanced with AI for real-time analysis, optimisation, and security. Examples include Copilot, Amazon Q Developer, Datadog AI, GitLab AI, Harness, Spacelift, Azure DevOps AI, and Snyk.

**AI-enabled performance testing**
Systems that simulate realistic load and detect regressions before deployment using AI-generated scenarios based on real usage patterns.

**AI-first code review**
Using AI review tools to identify issues before submitting a pull request, providing a first pass on quality, security, and style before human review.

**AI-generated documentation**
Automatic creation of diagrams and technical documents directly from code or system context.

**AI-native development**
A development approach that embeds AI models and automation into every phase of the software development lifecycle (SDLC) to improve speed, quality, and collaboration.

**AI-powered IDEs**
Intelligent development environments such as Cursor and Windsurf with deep codebase contextual awareness, enabling conversational editing and agentic workflows. See [`Dev-Tools/AI-Powered-IDEs.md`](./Dev-Tools/AI-Powered-IDEs.md).

**AI-powered test generation**
Automatically generating test cases based on patterns learned from initial tests and code behaviour, reducing manual test authoring.

**Application programming interface (API)**
A programmatic interface that allows software components or external services to communicate with each other through defined methods and data formats.

**Architectural recommendations**
AI-driven suggestions for optimal system architecture based on requirements and constraints.

**Architecture brainstorming**
The process of planning software structure using artificial intelligence — generating candidate architectures, comparing trade-offs, and producing design documentation from natural language descriptions.

**Automated security integration**
Continuous AI-based vulnerability scanning embedded directly into development and deployment workflows.

**Automated test maintenance**
AI updates or removes tests as the codebase evolves to keep test suites accurate and relevant.

**Autonomous agent**
An AI agent that can independently execute multi-step tasks without requiring continuous human prompts or intervention.

**Autonomous release orchestration**
AI-managed deployments that automatically scale resources and apply techniques such as blue-green or canary releases to minimise downtime and risk.

**Autonomous testing**
AI systems that independently detect, analyse, and fix software defects.

---

## B

**Bias in AI**
Harmful outcomes caused by training data that reflects stereotypes or exclusions, leading AI models to produce outputs that disadvantage certain groups or use cases.

**Black-box model**
A model whose inner workings are not interpretable or explainable — inputs and outputs are observable but the internal reasoning process is not.

**Blue-green deployments with AI**
AI-driven orchestration of blue-green release strategies, where AI manages traffic switching, monitors health checks, auto-scales resources based on demand predictions, and triggers automatic rollback if anomalies are detected.

**Boilerplate code**
Standard, repetitive code that is reused across projects with little modification — a common target for AI-assisted code generation to reduce manual effort.

---

## C

**Cascade indexing**
An automated indexing feature (associated with AI-native IDEs such as Windsurf) that enables multi-file, coherent code generation by maintaining a live index of the entire codebase.

**Checkmarx One Developer Assist**
An AI-native IDE extension providing real-time security analysis for AI-generated code, surfacing vulnerabilities as developers write rather than at review time.

**CI/CD (continuous integration / continuous deployment)**
Automated processes that build, test, and deploy code to streamline software delivery.

**Code generation**
The ability of an LLM to create complete functions or applications from natural-language prompts.

**Code refactoring**
The process of restructuring or reorganising existing code to improve readability, maintainability, performance, or scalability without changing its external behaviour or functionality.

**Code review**
The evaluation of code for quality, correctness, security, and adherence to standards — increasingly augmented by AI tools that provide a first automated pass before human review.

**Compute / computing power**
The processing capacity — typically measured in FLOPS or GPU hours — required to train, fine-tune, and run inference on AI models.

**Context injection**
Adding retrieved, relevant information (such as documents, code snippets, or data) into a prompt so the LLM can use it as part of its response.

**Context routing**
Choosing the most appropriate data source or retrieval method for a given request, based on the query type, available knowledge bases, and desired output format.

**Context window**
The amount of information a large language model can process at one time.

**Custom AI workflows**
Internal tools leveraging APIs such as OpenAI's for code review, debugging, and automation, tailored to an organisation's specific development processes.

---

## D

**Decision-making**
The reasoning process an agent uses for selecting which action to take next, based on its current state, goals, and available information.

**Dependency overuse**
AI-generated code introducing unnecessary packages, increasing attack surface and long-term maintenance risks.

**Design pattern recognition**
AI detection of proven design patterns from past projects to guide new system designs.

**Deterministic system**
A system that produces the same output every time for the same input, with no randomness or variability — the opposite of a probabilistic AI model.

**Developer productivity insights**
Patterns and analytics showing when AI improves or slows development depending on task complexity, helping teams calibrate AI tool usage.

**Developer productivity metrics**
Measures such as delivery speed, code churn, and bug density that quantify AI's impact on engineering output.

**DevSecOps**
A practice that integrates continuous security checks into DevOps workflows throughout development and deployment.

---

## E

**Embedding**
A numerical vector representation of text (or other data) that captures semantic meaning, enabling similarity comparison and retrieval in machine learning systems. See also *vector embeddings*.

**Enterprise AI adoption**
Real-world use of AI to accelerate workflows at scale, as demonstrated by organisations such as Goldman Sachs and BMW deploying AI coding assistants across engineering teams.

**Environment**
The external system, tool, or world that an AI agent interacts with — the source of percepts and the target of actions.

**Ethical AI**
Practices ensuring AI systems operate fairly, safely, and responsibly, including transparency, accountability, and protection against bias and misuse.

**Execution response**
The output returned by a tool or function call, including results, status codes, or error messages, used by an agent to inform its next action.

**Explicit programming**
The approach of writing detailed, rule-based instructions manually — conditional logic, fixed workflows, hard-coded rules — rather than using AI-generated or learned behaviours.

---

## F

**Fail-safe route**
A predefined fallback path that an agent follows when required data is missing, invalid, or unavailable, ensuring continued operation without catastrophic failure.

**Failure recovery**
An agent's capacity to detect errors and adjust its strategy or retry with a different approach rather than halting entirely.

**Fairness and transparency**
Using balanced training data, documenting model decisions, and disclosing AI-generated output so that stakeholders can evaluate and trust AI system behaviour.

**Fine-tuning**
Customising a pre-trained AI model by continuing training with new, domain-specific data to improve performance on specific tasks — also called model fine-tuning.

---

## G

**GitHub Advanced Security (GHAS)**
A suite of GitHub tools for identifying vulnerabilities in AI-generated and human-written code, including secret scanning, code scanning, and dependency review.

**Goal-based agent**
An agent that chooses actions based on progress toward a defined goal, simulating future states to find the action most likely to achieve its objective. See [`AI Agents/Overview.md`](./AI%20Agents/Overview.md).

**Golden versions**
Sonatype's concept of recommended dependency versions that ensure security and compatibility, guiding teams away from known-vulnerable package releases.

**Graphics processing unit (GPU)**
A processor used for accelerating AI computation, particularly the parallel matrix operations required for training and inference on large models.

**Grounding**
The process of incorporating verified external information — such as documents, databases, or APIs — into an LLM's response to ensure accuracy and reduce hallucinations.

**Guardrails**
Policies or system checks that prevent hallucinations and validate AI outputs before they reach users or downstream systems.

---

## H

**Hallucination**
When an LLM generates plausible but incorrect or fabricated outputs.

**Hallucinatory dependencies**
Non-existent libraries suggested by AI tools. A security risk because attackers can register those package names and later publish malicious code under them (also called dependency confusion or package squatting).

**Human-in-the-loop**
A system design where human approval or review is required for certain actions before an agent proceeds, maintaining oversight over consequential or irreversible decisions.

**Hybrid agent**
An agent that combines multiple agent architectures — for example, using rule-based reflex logic for routine decisions and goal-based or learning approaches for complex situations.

---

## I

**Incident prediction**
AI detection of anomalies and early-warning signals that forecast system failures before they occur.

**Industry knowledge base**
An external general knowledge source — such as a public documentation corpus or industry dataset — that provides added context to an agent or RAG system.

**Inference**
The process of running a trained AI model on new input data to generate predictions or outputs (such as text, classifications, or recommendations) without further training.

**Infrastructure optimisation**
AI-driven monitoring that automatically adjusts computing resources to maintain optimal performance and manage costs.

**Insights Assist**
A Checkmarx feature providing organisation-wide visibility into security risks across all projects and development teams.

**Integrated development environment (IDE)**
A software application that provides a comprehensive environment for writing, testing, and debugging code, typically combining a code editor, build tools, and a debugger.

**Intellectual property risk**
The possibility that AI-generated content reproduces copyrighted work from training data, creating legal exposure for organisations that ship that code.

**Intelligent CI/CD orchestration**
AI-enhanced pipeline management that predicts build times, analyses changes, and recommends optimal deployments.

**Intelligent refactoring**
AI-powered restructuring of code to improve clarity and maintainability while preserving behaviour.

**Intelligent test generation**
Automatic creation of unit, integration, and end-to-end tests based on code and requirements.

**Internal knowledge base**
A collection of private organisational documents — wikis, runbooks, previous code, design docs — used as a retrieval source in RAG systems.

**Internal state**
The information an agent stores internally, such as past observations, goals, memory, and intermediate reasoning, which it uses to guide future actions.

---

## J

**Jupyter notebook**
An interactive computing environment that combines live code, text, equations, and visualisations in a single document — widely used for AI experimentation, data exploration, and sharing reproducible analyses.

---

## L

**Large language model (LLM)**
An advanced AI system trained on massive datasets to process and generate language, code, and multimodal content.

**Learning agent**
An agent that improves its performance over time by updating its behaviour based on feedback from the environment, using components such as a critic, learning element, and problem generator. See [`AI Agents/Overview.md`](./AI%20Agents/Overview.md).

**LLM as an agent**
When a large language model acts as the decision-making core of an agent — choosing which tools to call, which data to retrieve, and in what sequence, rather than simply generating a response.

**LLM frameworks**
Libraries such as Hugging Face, LangChain, and LlamaIndex for building NLP applications.

**LLM-powered test generation**
The use of large language models to create executable tests from natural language descriptions, enabling non-engineers to contribute to test coverage.

**Local data source**
A local file or codebase exposed to an agent as a tool, allowing it to read, search, or modify project files directly.

---

## M

**Machine learning (ML)**
A field of AI where models use algorithms to learn from data to make predictions and automate decisions.

**MCP client**
The component within an application that communicates with MCP servers — relaying available tools to the LLM and forwarding tool invocations to the appropriate server.

**MCP host**
The application or IDE that embeds the MCP client and provides the user-facing interface — for example, Cursor or Claude Code acting as a host for connected MCP servers.

**MCP server**
A backend service that exposes tools, data sources, or capabilities to AI agents via the Model Context Protocol. See also *Model Context Protocol (MCP)*.

**Memory**
The storage an agent uses to retain results, context, or state across steps — enabling it to refer to earlier observations when making later decisions.

**Missing input validation**
A common flaw in AI-generated code that occurs when user inputs are not sanitised, making systems vulnerable to injection attacks such as SQL injection and XSS.

**Model Context Protocol (MCP)**
A standardised protocol that governs how AI models connect to external tools and services, enabling consistent tool registration, invocation, and monitoring across different agent frameworks and IDEs.

**Model generalisation**
The ability of a trained model to apply learned patterns to new, unseen data without overfitting to the training set.

**Model-based agent**
An agent that maintains an internal model of the world — tracking how the environment changes and how its own actions affect it — rather than reacting purely to immediate percepts. See [`AI Agents/Overview.md`](./AI%20Agents/Overview.md).

**Multi-model interface**
A platform that enables comparison and evaluation of multiple AI models by running the same tasks or prompts across different model options simultaneously.

**Multi-server configuration**
An MCP setup where an agent is connected to multiple MCP servers to access a broader set of tools, data sources, and services, improving redundancy, scalability, and task coverage.

**Multi-source retrieval**
Retrieving data from multiple sources — for example, a vector database, a relational database, and a live API — to build richer context for an LLM's response.

**Multi-step reasoning**
Performing several reasoning steps in sequence before arriving at a final answer, allowing the agent to break down complex problems into manageable sub-problems.

**Multimodal capabilities**
The ability of AI models to understand and generate text, images, audio, video, and code.

---

## N

**Natural language processing (NLP)**
A field of AI that enables computers to understand, analyse, and generate human language.

**Neural network**
A machine learning model structured as layers of interconnected nodes (neurons) that learn to transform inputs into outputs by adjusting the weights of connections during training.

**NLP-based testing**
An approach to test automation where tests are written in plain English and converted to executable scripts via natural language processing. Tools such as testRigor and KaneAI implement this approach, reducing maintenance overhead and lowering the barrier for non-technical contributors.

**NoSQL database**
A non-relational database that stores data in flexible formats such as documents, key-value pairs, or graphs instead of fixed tables — designed for high scalability and rapid ingestion of unstructured data common in AI workflows.

---

## O

**Observation**
The intake of information from the environment, previous tool outputs, or user input that an agent uses to update its understanding before deciding its next action.

**On-premises deployment**
Running software on infrastructure owned, managed, and maintained by the organisation — typically located on-site or in a private data centre — as opposed to cloud-hosted services.

**Optimistic locking**
A concurrency control technique that allows multiple transactions to proceed without locking resources upfront, checking for conflicts only at commit time — recommended by AI tools to resolve race conditions with minimal performance overhead.

**OWASP Top 10 for LLMs**
A security standard listing the ten highest-risk vulnerabilities specific to large language model applications, including prompt injection, insecure output handling, and training data poisoning.

---

## P

**Pattern-based vulnerability replication**
When AI models learn from and copy insecure patterns present in existing codebases, multiplying flaws across newly generated code at scale.

**Percepts / perceptions**
The inputs an agent receives from its environment via sensors — the raw data from which it builds its understanding of the current world state.

**Performance optimisation modelling**
AI simulation that predicts system performance under different loads and recommends scaling strategies.

**Performance testing optimisation**
AI-driven load simulations that uncover performance bottlenecks before deployment.

**PKCE (Proof Key for Code Exchange)**
A security enhancement for OAuth 2.0 that protects authorisation code flows against interception attacks, commonly recommended by AI code generators for public clients.

**Planner**
A subcomponent of an agent or agentic framework that breaks a high-level goal into a sequence of smaller, executable tasks.

**Policy**
A mapping from states or percepts to actions — the decision rule that tells an agent what to do in any given situation.

**Policy Assist**
A Checkmarx agent that enforces secure coding policies directly within CI/CD pipelines, blocking non-compliant code before it reaches production.

**Predictive defect detection**
AI analysis that identifies high-risk areas of code likely to contain defects.

**Predictive deployment analytics**
AI analysis of patterns and history to identify the safest and most efficient deployment windows.

**Predictive deployment intelligence**
AI that analyses historical deployment data to forecast failures and enable proactive rollback strategies before issues affect production.

**Predictive requirement modelling**
AI analysis that forecasts future requirements and estimates complexity using historical data.

**Privacy risk**
Improper handling of datasets that contain personal information without consent, creating regulatory exposure under frameworks such as GDPR and CCPA.

**Prompt augmentation**
Enhancing a prompt with selected context — retrieved documents, user history, tool outputs — before sending it to an LLM to improve the relevance and accuracy of the response.

**Prompt construction**
Assembling the final prompt by combining the user's query with relevant context, instructions, and constraints before sending it to an LLM.

**Prompt engineering**
Crafting precise prompts to guide LLM behaviour.

**Prompt injection**
A type of attack where malicious text causes an AI model to ignore its safeguards, follow unintended instructions, or introduce vulnerabilities into generated outputs. Listed as the top risk in the OWASP Top 10 for LLM applications.

**Push protection**
A GitHub Advanced Security (GHAS) feature that blocks commits containing exposed secrets — such as API keys or credentials — before they reach the repository.

---

## Q

**Query**
A request submitted to a retrieval system or LLM that triggers the retrieval and generation pipeline.

**Query routing**
Directing a query to the correct data source, retrieval method, or MCP server based on the content and type of the request.

---

## R

**RAG pipeline**
A workflow involving user input, retrieval of relevant external data, prompt construction with that context, and output generation by an LLM.

**Reactive agent**
An agent that responds directly to current inputs without maintaining memory of past interactions — equivalent to a simple reflex agent. Fast but unable to handle situations not covered by its rules.

**Real-time code review**
Instant AI feedback that flags security issues, style errors, and best-practice violations as code is written.

**Reasoning**
The internal thought process an agent uses to decide what to do next — weighing observations, goals, memory, and available tools to select an action.

**Reflection**
When an agent reviews its own output or reasoning, identifies errors or improvement opportunities, and adjusts its approach or next steps accordingly.

**Reinforcement learning (RL)**
A machine learning paradigm where an agent learns by receiving reward signals from the environment — reinforcing actions that lead to desirable outcomes and discouraging those that do not.

**Relational database**
A structured, table-based database that organises data into rows and columns with defined relationships between tables, queried using SQL.

**Relevance determination**
Evaluating a user query to choose the correct data source or retrieval strategy for producing an accurate response.

**Relevance filtering**
The process of evaluating retrieved information and keeping only the most relevant chunks for the task, discarding irrelevant or low-value results before passing context to an LLM.

**Representational state transfer API (REST API)**
A standardised interface for web services that uses HTTP methods (GET, POST, PUT, DELETE) to exchange data in a stateless, resource-oriented architecture.

**Requirement validation**
A quality check that ensures requirements are accurate, consistent, and aligned with business rules.

**Requirements analysis**
The process of interpreting business needs and converting them into clear, structured requirements.

**Responsive design**
A web design approach that adapts layouts and components to different screen sizes and devices, ensuring consistent usability across desktop, tablet, and mobile.

**Retrieval-augmented generation (RAG)**
An architectural framework that improves the accuracy and reliability of LLM outputs by retrieving relevant, up-to-date information from external data sources before generating a response.

**Reward function**
A mathematical function that assigns a numerical score to an action or outcome, indicating how desirable it is. This score guides an agent's learning and decision-making by reinforcing beneficial behaviours.

**Runtime adversarial testing**
Testing LLM-based systems for prompt injection, data leaks, and model inversion attacks at runtime, validating that safeguards hold under realistic adversarial conditions.

---

## S

**Scalability**
A system's ability to maintain performance and reliability as workload, data volume, or user demand increases.

**Security scan**
An automated process that analyses code, dependencies, or infrastructure configuration to detect vulnerabilities before deployment.

**Security-first AI development tools**
Tools designed to detect and mitigate AI-related vulnerabilities throughout the development lifecycle, such as Checkmarx One, Snyk, and GitHub Advanced Security.

**Self-critique / self-evaluation**
When an agent reviews its own output and reasoning to detect errors, inconsistencies, or missed requirements — and uses that assessment to improve future performance or immediately revise the current output.

**Self-healing infrastructure**
Systems that automatically detect, diagnose, and resolve infrastructure issues without human intervention, often using AI to identify root causes and apply fixes.

**Self-healing test frameworks**
AI tools that detect changes to element locators or application structure and update automated tests accordingly, keeping test suites accurate as the codebase evolves.

**Semantic search**
A search method that retrieves meaning-related results rather than keyword matches.

**Serverless function**
Code executed on demand in a managed cloud environment without requiring dedicated server infrastructure — the cloud provider handles provisioning, scaling, and availability.

**Shadow AI**
Untracked or unauthorised AI models integrated into development workflows without security oversight, creating governance and compliance blind spots.

**Similarity search**
Finding data points — typically vector embeddings — that are semantically close to a query vector, used in RAG systems to retrieve the most contextually relevant documents.

**Single-call RAG**
A RAG pattern where the model is called once — retrieving context and generating the answer in a single request — as opposed to multi-step agentic RAG that iterates across multiple calls.

**Snyk MCP security scanning**
Snyk's implementation of Model Context Protocol integration that embeds real-time vulnerability scanning into AI-powered IDEs such as Cursor and Windsurf, detecting toxic code flows and flagging security issues in AI-generated suggestions before a developer accepts them.

**Software development lifecycle (SDLC)**
A structured process for planning, designing, building, testing, deploying, and maintaining software systems.

**Specialised AI tools**
Platforms such as Code Llama, watsonx Code Assistant, and CodeWP built for targeted development contexts — on-premises deployment, regulated industries, or specific technology stacks. See [`Dev-Tools/Open-Source-and-Specialised-Tools.md`](./Dev-Tools/Open-Source-and-Specialised-Tools.md).

**Stability**
Consistent, predictable behaviour across multiple runs or sessions — an important property for production AI systems where reproducibility matters.

**Static analysis**
Checking code for errors, security issues, or style violations without executing it — performed by tools that parse and analyse the source directly.

---

## T

**Task decomposition**
Breaking a complex, high-level problem into smaller, independently executable tasks that an agent or planner can address in sequence or in parallel.

**Task-adaptive retrieval**
Choosing a retrieval strategy — keyword search, semantic search, structured query, or API call — based on the nature of the current task rather than applying a fixed method to all queries.

**Test data**
Data used to evaluate a trained AI model's performance on unseen examples, measuring generalisation rather than memorisation.

**Tool invocation**
The act of an agent calling and executing an external tool — such as an API, database query, or code interpreter — to perform a task it cannot complete through reasoning alone.

**Tool registry**
The set of tools (functions, APIs, or services) exposed by an MCP server and available for an agent to discover and invoke.

**Tool selection**
The process of choosing which tool to invoke for a given sub-task, based on the tool's registered description and the agent's current goal.

**Tool use**
The ability of an agent to call external functions, APIs, or utilities to complete tasks — extending the model's capabilities beyond what it can achieve through language generation alone.

**Traditional programming**
The approach where developers explicitly specify all application logic through deterministic, rule-based code — as opposed to AI-generated or learned behaviours.

**Training data**
The large-scale dataset used to teach an AI model how to identify patterns, make predictions, or generate text. The quality, diversity, and representativeness of training data directly affect model performance and bias.

**Transformer model**
A neural architecture using self-attention to understand context in text.

**Transition model**
A description of how an agent's actions change the state of the environment — used by goal-based and utility-based agents to simulate future outcomes before selecting an action.

---

## U

**User story generation**
The automated creation of user stories and acceptance criteria from high-level business descriptions.

**Utility function**
A mathematical function that estimates how desirable a particular outcome or state is, assigning a numerical score that a utility-based agent uses to rank and select actions.

**Utility-based agent**
An agent that selects actions based on the highest expected utility — considering not just whether a goal is met, but how desirable different outcomes are across multiple dimensions. See [`AI Agents/Overview.md`](./AI%20Agents/Overview.md).

---

## V

**Validation data**
Data used during training to tune a model's hyperparameters and monitor for overfitting, separate from both training data and test data.

**Vector database**
A specialised storage system that indexes data as high-dimensional vector embeddings, enabling efficient similarity searches to retrieve the most contextually relevant information.

**Vector embeddings**
Numerical vector representations of text used for semantic comparison and retrieval.

**Visual AI testing**
The use of computer vision and AI — as implemented by tools such as Applitools Eyes — to validate UI layouts across browsers, devices, and screen sizes, distinguishing genuine regressions from expected rendering differences such as font anti-aliasing or sub-pixel shifts.
