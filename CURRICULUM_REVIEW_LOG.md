# Curriculum Review Log

Append-only history of retention assessments. **Do not edit or delete** prior entries. Each review corresponds to one topic and one `reviewed_at` date.

Companion: [CURRICULUM_RETENTION.md](CURRICULUM_RETENTION.md) · [Curriculum-Master-Index.md](Curriculum-Master-Index.md)

Log format: one `## {reviewed_at} — \`{topic_id}\` {topic name}` section per review, with a field table. Incomplete reviews omit `total` and `classification` or mark them empty.

---

## 2026-12-21 — `1.3` Closures


| Field | Value |
| --- | --- |
| recall | 2 |
| technical_reasoning | 2 |
| practical_application | 2 |
| total | 6 |
| classification | strong |
| incomplete | False |
| consecutive_strong_after | 1 |
| next_review | 2026-12-28 |
| source | copilot |
| notes | Correctly predicted independent closure counter outputs and explained lexical environments and retained bindings. |

---

## 2026-12-21 — `1.4` Objects & References


| Field | Value |
| --- | --- |
| recall | 2 |
| technical_reasoning | 2 |
| practical_application | 2 |
| total | 6 |
| classification | strong |
| incomplete | False |
| consecutive_strong_after | 1 |
| next_review | 2026-12-28 |
| source | copilot |
| notes | Correctly predicted object reference equality and mutation behaviour, explaining shared references and distinct object identities. |

---

## 2026-12-21 — `1.5.2` Event Loop


| Field | Value |
| --- | --- |
| recall | 2 |
| technical_reasoning | 2 |
| practical_application | 1 |
| total | 5 |
| classification | strong |
| incomplete | False |
| consecutive_strong_after | 1 |
| next_review | 2026-12-28 |
| source | copilot |
| notes | Initially confused timer callbacks with microtasks. After correction, accurately predicted execution order and explained microtask processing before subsequent tasks. |

---

## 2026-12-21 — `1.5.3` Microtasks vs Macrotasks


| Field | Value |
| --- | --- |
| recall | 2 |
| technical_reasoning | 2 |
| practical_application | 1 |
| total | 5 |
| classification | strong |
| incomplete | False |
| consecutive_strong_after | 1 |
| next_review | 2026-12-28 |
| source | copilot |
| notes | Correctly distinguished Promise microtasks from timer tasks after reinforcement. Explained that newly queued microtasks are drained before the next task. |

---

## 2026-12-22 — `1.1` Execution Contexts


| Field | Value |
| --- | --- |
| recall | 2 |
| technical_reasoning | 2 |
| practical_application | 2 |
| total | 6 |
| classification | strong |
| incomplete | False |
| consecutive_strong_after | 1 |
| next_review | 2026-12-29 |
| source | copilot |
| notes | Correctly calculated execution output, identified execution contexts and explained lexical scope resolution. |

---

## 2026-12-22 — `1.5.4` `this` Keyword


| Field | Value |
| --- | --- |
| recall | 2 |
| technical_reasoning | 2 |
| practical_application | 1 |
| total | 5 |
| classification | strong |
| incomplete | False |
| consecutive_strong_after | 1 |
| next_review | 2026-12-29 |
| source | copilot |
| notes | Initially uncertain about standalone function invocation and Function.call. After reinforcement, correctly explained explicit this binding and function arguments. Minor calculation error in application. |

---

## 2026-12-22 — `1.6.1` Prototype Chain


| Field | Value |
| --- | --- |
| recall | 2 |
| technical_reasoning | 2 |
| practical_application | 2 |
| total | 6 |
| classification | strong |
| incomplete | False |
| consecutive_strong_after | 1 |
| next_review | 2026-12-29 |
| source | copilot |
| notes | Correctly distinguished constructor.prototype from instance internal prototype, identified shared inherited methods and explained prototype-based property lookup. |

---

## 2026-12-23 — `1.2` Scope & Lexical Scope


| Field | Value |
| --- | --- |
| recall | 2 |
| technical_reasoning | 2 |
| practical_application | 1 |
| total | 5 |
| classification | strong |
| incomplete | False |
| consecutive_strong_after | 1 |
| next_review | 2026-12-30 |
| source | copilot |
| notes | Correctly identified lexical scope and explained that callbacks retain their defining environment. Understood shared closure state but initially calculated mutation outputs incorrectly. |

---

## 2026-12-23 — `1.5.1` Call Stack


| Field | Value |
| --- | --- |
| recall | 1 |
| technical_reasoning | 2 |
| practical_application | 1 |
| total | 4 |
| classification | developing |
| incomplete | False |
| consecutive_strong_after | 0 |
| next_review | 2026-12-26 |
| source | copilot |
| notes | Initially confused nested function execution order. After reinforcement, correctly explained LIFO and return-to-caller behaviour. Minor output error remained and the currently executing function was omitted from the call stack. |

---

## 2026-12-23 — `1.6.2` Constructors


| Field | Value |
| --- | --- |
| recall | 2 |
| technical_reasoning | 2 |
| practical_application | 2 |
| total | 6 |
| classification | strong |
| incomplete | False |
| consecutive_strong_after | 1 |
| next_review | 2026-12-30 |
| source | copilot |
| notes | Correctly predicted constructor outputs, identified own versus inherited properties, explained prototype linkage and shared methods, and demonstrated property shadowing through instance-level method replacement. |

---

## 2026-12-23 — `1.5.1` Call Stack


| Field | Value |
| --- | --- |
| recall | 2 |
| technical_reasoning | 2 |
| practical_application | 1 |
| total | 5 |
| classification | strong |
| incomplete | False |
| consecutive_strong_after | 1 |
| next_review | 2026-12-30 |
| source | copilot |
| notes | Correctly predicted A, C, B, D and explained that outer resumes after inner returns. Identified all active execution contexts but reversed outer and inner in bottom-to-top stack order. |

---

## 2026-12-26 — `1.5.2` Event Loop


| Field | Value |
| --- | --- |
| recall | 2 |
| technical_reasoning | 2 |
| practical_application | 2 |
| total | 6 |
| classification | strong |
| incomplete | False |
| consecutive_strong_after | 2 |
| next_review | 2027-01-09 |
| source | copilot |
| notes | Correctly predicted A, F, B, D, C, E. Understood that C is queued after D, with minor imprecision about the first Promise callback pausing. |

---

## 2026-12-26 — `1.2` Scope & Lexical Scope


| Field | Value |
| --- | --- |
| recall | 2 |
| technical_reasoning | 2 |
| practical_application | 2 |
| total | 6 |
| classification | strong |
| incomplete | False |
| consecutive_strong_after | 2 |
| next_review | 2027-01-09 |
| source | copilot |
| notes | Correctly predicted 20 and explained that lexical scope is determined by function definition rather than invocation. |

---

## 2026-12-26 — `1.4` Objects & References


| Field | Value |
| --- | --- |
| recall | 2 |
| technical_reasoning | 2 |
| practical_application | 1 |
| total | 5 |
| classification | strong |
| incomplete | False |
| consecutive_strong_after | 2 |
| next_review | 2027-01-09 |
| source | copilot |
| notes | Correctly explained shared object references and distinct object identities. Incorrectly predicted the original name and skills after mutations through a shared reference. |

---

