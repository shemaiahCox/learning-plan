# Curriculum coverage report

Generated from the Master Index and `scripts/curriculum_structure_spec.json`.
Do not edit the figures by hand. Coverage measures curriculum structure, not learner completion.

## Summary

| Measure | Value |
| --- | ---: |
| Total assessable leaves | 130 |
| Fully structured leaves | 130 |
| Partially structured leaves | 0 |
| Leaves missing structure | 0 |
| Official subtopic count | 353 |
| Documentation-only reference items | 25 |
| Coverage percentage | 100.00% |
| Missing learning objectives | 0 |
| Missing practical exercises | 0 |
| Missing assessment criteria | 0 |
| Invalid prerequisite references | 0 |
| Duplicate curriculum IDs | 0 |
| Potentially overlapping topics | 18 |

Coverage percentage = fully structured leaves / total assessable leaves × 100.
Learner completion is separate: 11 Master Index leaves are complete.

## Missing structure details

- Missing learning objectives: none
- Missing practical exercises: none
- Missing assessment criteria: none
- Invalid prerequisite references: none
- Duplicate curriculum IDs: none

## Potentially overlapping topics

- `1.6.3`, `1.6.4`: 1.6.3 teaches class syntax, fields, accessors, statics, extends, override, and super. 1.6.4 teaches when to inherit, composition, substitutability, and polymorphism.
- `1.6.2`, `1.6.3.7`: Constructors remain the new and prototype leaf. Classes apply that model in class syntax.
- `1.6.1`, `1.6.3`: Prototype lookup stays in 1.6.1. Classes recall it.
- `1.5.2`, `1.5.3`: Event loop first; microtask drain second.
- `1.6.3`, `4.4`, `4.5`, `5.4`: Phase 1 teaches mechanism. 4.4, 4.5, and 5.4 teach language application.
- `3.1`, `11.1`: Phase 3 queries data. Phase 11 reasons about evidence.
- `6.3`, `6.4`: Identity first, permission second.
- `8.1`, `8.2`: Images and build first; container model second.
- `5.7`, `10.2`: pytest mechanics stay in Python. Strategy and the test pyramid stay in professional engineering.
- `6.8`, `7.1`: Cache mechanics first; system-level performance reasoning later.
- `2.2`, `12.4.1`, `12.4.2`: 2.2 teaches array costs. 12.4 teaches Go slices, headers, append, and aliasing.
- `2.3`, `12.4.3`: 2.3 teaches hash maps. 12.4.3 teaches Go map lookup, mutation, iteration, and later concurrency limits.
- `1.6.4`, `12.5.4`: 1.6.4 teaches composition versus inheritance. 12.5.4 teaches Go embedding and interfaces, not class inheritance.
- `1.5.2`, `5.6`, `12.9`: 1.5.2 and 5.6 teach other concurrency models. 12.9 teaches goroutines, channels, and context.
- `6.1`, `6.2`, `12.11`: Phase 6 teaches HTTP and REST. 12.11 teaches the Go net/http application.
- `3.9`, `3.10`, `12.12.3`: 3.9 and 3.10 teach transactions and isolation. 12.12.3 teaches database/sql transaction management.
- `5.7`, `10.2`, `12.13`: 5.7 teaches pytest. 10.2 teaches strategy. 12.13 teaches the Go testing toolchain.
- `8.1`, `8.2`, `10.3`, `12.15`: Phase 8 and 10.3 teach containers and CI. 12.15 teaches packaging and operating a Go service.

## Per-leaf coverage

| Leaf ID | Title | Coverage status | Official subtopics | Objectives | Exercises | Criteria | Prerequisites valid | Outstanding structural work |
| --- | --- | --- | ---: | --- | --- | --- | --- | --- |
| `1.1` | Execution Contexts | FULLY STRUCTURED | 0 | yes | yes | yes | yes | none |
| `1.2` | Scope & Lexical Scope | FULLY STRUCTURED | 0 | yes | yes | yes | yes | none |
| `1.3` | Closures | FULLY STRUCTURED | 0 | yes | yes | yes | yes | none |
| `1.4` | Objects & References | FULLY STRUCTURED | 0 | yes | yes | yes | yes | none |
| `1.5.1` | Call Stack | FULLY STRUCTURED | 0 | yes | yes | yes | yes | none |
| `1.5.2` | Event Loop | FULLY STRUCTURED | 0 | yes | yes | yes | yes | none |
| `1.5.3` | Microtasks vs Macrotasks | FULLY STRUCTURED | 0 | yes | yes | yes | yes | none |
| `1.5.4` | `this` Keyword | FULLY STRUCTURED | 0 | yes | yes | yes | yes | none |
| `1.6.1` | Prototype Chain | FULLY STRUCTURED | 0 | yes | yes | yes | yes | none |
| `1.6.2` | Constructors | FULLY STRUCTURED | 0 | yes | yes | yes | yes | none |
| `1.6.3` | Classes | FULLY STRUCTURED | 6 | yes | yes | yes | yes | none |
| `1.6.4` | Inheritance | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `2.1` | Big O Notation | FULLY STRUCTURED | 2 | yes | yes | yes | yes | none |
| `2.2` | Arrays | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `2.3` | Hash Tables | FULLY STRUCTURED | 2 | yes | yes | yes | yes | none |
| `2.4` | Stacks & Queues | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `2.5` | Linked Lists | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `2.6` | Trees | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `2.7` | Graphs | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `2.8` | Sorting Algorithms | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `2.9` | Searching Algorithms | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `3.1` | Data Composition | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `3.2` | SQL Fundamentals | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `3.3` | SELECT Statements | FULLY STRUCTURED | 2 | yes | yes | yes | yes | none |
| `3.4` | Filtering & Sorting | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `3.5` | Joins | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `3.6` | Aggregations | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `3.7` | Subqueries | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `3.8` | Indexes | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `3.9` | Transactions | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `3.10` | Isolation Levels | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `3.11` | Query Optimisation | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `3.12` | Database Design | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `3.13` | Data Quality | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `3.14` | Concurrency & Locking | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `3.15` | Data at Scale | FULLY STRUCTURED | 2 | yes | yes | yes | yes | none |
| `4.1` | PHP Runtime | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `4.2` | Variables & Scope | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `4.3` | Functions & Closures | FULLY STRUCTURED | 2 | yes | yes | yes | yes | none |
| `4.4` | OOP Fundamentals | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `4.5` | Inheritance & Interfaces | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `4.6` | Composer | FULLY STRUCTURED | 2 | yes | yes | yes | yes | none |
| `4.7` | Dependency Injection | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `4.8` | Design Patterns | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `4.9` | WordPress Internals | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `4.10` | Laravel Concepts | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `4.11` | Security & Performance | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `5.1` | Python Runtime | FULLY STRUCTURED | 2 | yes | yes | yes | yes | none |
| `5.2` | Variables & Memory | FULLY STRUCTURED | 2 | yes | yes | yes | yes | none |
| `5.3` | Functions & Closures | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `5.4` | OOP Fundamentals | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `5.5` | Packages & Virtual Environments | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `5.6` | AsyncIO | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `5.7` | Testing | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `5.8` | FastAPI | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `5.9` | Production Python | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `6.1` | HTTP Fundamentals | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `6.2` | REST APIs | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `6.3` | Authentication | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `6.4` | Authorization | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `6.5` | Sessions & Cookies | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `6.6` | JWT | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `6.7` | OAuth | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `6.8` | Caching | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `6.9` | Message Queues | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `6.10` | Event-Driven Architecture | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `7.1` | Scalability | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `7.2` | Load Balancing | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `7.3` | Distributed Systems | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `7.4` | CAP Theorem | FULLY STRUCTURED | 2 | yes | yes | yes | yes | none |
| `7.5` | Reliability Patterns | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `7.6` | Service Boundaries | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `7.7` | High-Level Architecture Design | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `8.1` | Docker | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `8.2` | Containers | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `8.3` | Azure Fundamentals | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `8.4` | Azure Identity | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `8.5` | Azure Functions | FULLY STRUCTURED | 2 | yes | yes | yes | yes | none |
| `8.6` | Azure Container Apps | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `8.7` | Azure AI Search | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `8.8` | Infrastructure as Code | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `9.1` | LLM Fundamentals | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `9.2` | Prompt Engineering | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `9.3` | Document Preparation | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `9.4` | Embeddings | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `9.5` | Vector Search | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `9.6` | RAG | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `9.7` | Agent Design | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `9.8` | Evaluation | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `9.9` | AI Safety | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `9.10` | MCP | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `10.1` | Git Internals | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `10.2` | Testing Strategies | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `10.3` | CI/CD | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `10.4` | Observability | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `10.5` | Monitoring & Incident Response | FULLY STRUCTURED | 3 | yes | yes | yes | yes | none |
| `11.1` | Data Literacy Fundamentals | FULLY STRUCTURED | 2 | yes | yes | yes | yes | none |
| `11.2` | Types of Data | FULLY STRUCTURED | 2 | yes | yes | yes | yes | none |
| `11.3` | Data Sources & Collection | FULLY STRUCTURED | 2 | yes | yes | yes | yes | none |
| `11.4` | Data Structures & Formats | FULLY STRUCTURED | 2 | yes | yes | yes | yes | none |
| `11.5` | Data Quality & Validation | FULLY STRUCTURED | 2 | yes | yes | yes | yes | none |
| `11.6` | Data Cleaning & Preparation | FULLY STRUCTURED | 2 | yes | yes | yes | yes | none |
| `11.7` | Descriptive Statistics | FULLY STRUCTURED | 2 | yes | yes | yes | yes | none |
| `11.8` | Probability Fundamentals | FULLY STRUCTURED | 2 | yes | yes | yes | yes | none |
| `11.9` | Statistical Reasoning | FULLY STRUCTURED | 2 | yes | yes | yes | yes | none |
| `11.10` | Data Exploration & Analysis | FULLY STRUCTURED | 2 | yes | yes | yes | yes | none |
| `11.11` | Data Visualisation | FULLY STRUCTURED | 2 | yes | yes | yes | yes | none |
| `11.12` | Metrics, KPIs & Measurement | FULLY STRUCTURED | 2 | yes | yes | yes | yes | none |
| `11.13` | Correlation vs Causation | FULLY STRUCTURED | 2 | yes | yes | yes | yes | none |
| `11.14` | Bias & Misleading Data | FULLY STRUCTURED | 2 | yes | yes | yes | yes | none |
| `11.15` | Data Interpretation & Decision-Making | FULLY STRUCTURED | 2 | yes | yes | yes | yes | none |
| `11.16` | Data Storytelling & Communication | FULLY STRUCTURED | 2 | yes | yes | yes | yes | none |
| `11.17` | Data Governance & Privacy | FULLY STRUCTURED | 2 | yes | yes | yes | yes | none |
| `11.18` | Data Literacy for AI Systems | FULLY STRUCTURED | 2 | yes | yes | yes | yes | none |
| `12.1` | Go Foundations and Toolchain | FULLY STRUCTURED | 4 | yes | yes | yes | yes | none |
| `12.2` | Types and Control Flow | FULLY STRUCTURED | 4 | yes | yes | yes | yes | none |
| `12.3` | Functions and Error Handling | FULLY STRUCTURED | 4 | yes | yes | yes | yes | none |
| `12.4` | Data Structures and Strings | FULLY STRUCTURED | 4 | yes | yes | yes | yes | none |
| `12.5` | Pointers, Methods and Interfaces | FULLY STRUCTURED | 4 | yes | yes | yes | yes | none |
| `12.6` | Packages and API Design | FULLY STRUCTURED | 4 | yes | yes | yes | yes | none |
| `12.7` | Generics and Reflection | FULLY STRUCTURED | 4 | yes | yes | yes | yes | none |
| `12.8` | Memory and Runtime | FULLY STRUCTURED | 4 | yes | yes | yes | yes | none |
| `12.9` | Concurrency | FULLY STRUCTURED | 6 | yes | yes | yes | yes | none |
| `12.10` | Standard Library and I/O | FULLY STRUCTURED | 4 | yes | yes | yes | yes | none |
| `12.11` | HTTP and Backend Engineering | FULLY STRUCTURED | 4 | yes | yes | yes | yes | none |
| `12.12` | Database Engineering | FULLY STRUCTURED | 4 | yes | yes | yes | yes | none |
| `12.13` | Testing and Debugging | FULLY STRUCTURED | 4 | yes | yes | yes | yes | none |
| `12.14` | Performance Engineering | FULLY STRUCTURED | 4 | yes | yes | yes | yes | none |
| `12.15` | Production and Cloud-Native Go | FULLY STRUCTURED | 4 | yes | yes | yes | yes | none |
| `12.16` | Advanced Go and Capstones | FULLY STRUCTURED | 4 | yes | yes | yes | yes | none |
