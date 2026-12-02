# AI Coach

AI Coach helps you work out where an explanation or an argument stops making sense. Ask it to teach a concept, check your reasoning, or compare decisions under real constraints. This repository provides instructions for Codex, Hermes, and Claude Desktop.

[简体中文](README.md)

## Quick start

For Codex or Hermes, clone the repository and run the command for your host with Python 3. The installer uses the standard library.

```sh
git clone https://github.com/YitiAnz127/AI-Coach-Skill.git
cd AI-Coach-Skill
```

| Platform | Instructions | Installation |
| --- | --- | --- |
| Codex | [Codex/SKILL.md](skills/Codex/SKILL.md) | `python install.py codex` installs to `~/.agents/skills/ai-coach/` by default |
| Hermes | [Hermes/SKILL.md](skills/Hermes/SKILL.md) | `python install.py hermes` installs to `~/.hermes/skills/ai-coach/` by default and honors `HERMES_HOME` |
| Claude Desktop | [Claude Desktop/SKILL.md](skills/Claude%20Desktop/SKILL.md) | Open the file and paste its contents into the target project's instructions |

Use `python3` or `py -3` if that is how you launch Python. To select an existing custom directory, for example a Codex project directory, run `python install.py codex --skills-dir /path/to/project/.agents/skills`. Reinstalling the same file reports `Already installed`. If another version is present, the installer prints its location so you can compare it and keep your edits. For a manual installation, save the linked platform file as `SKILL.md` in the corresponding `ai-coach` directory.

In Codex, look for `ai-coach` in the skills list or invoke `$ai-coach` in a new conversation. Try a prompt that matches what you want to practice.

| Goal | Example prompt |
| --- | --- |
| Build a concept | “Show me one gradient descent update with three concrete numbers. Explain the direction first, then the learning rate.” |
| Find a gap | “I think a rise in validation loss means my learning rate is too high. Check my reasoning and suggest a small experiment that distinguishes possible causes.” |
| Compare approaches | “I have 200 labeled examples and need CPU inference. Compare a linear model with a small neural network. What result would change your recommendation?” |

Coaching uses the conversation context. Carrying preferences across sessions depends on the host's memory settings and capabilities. See the skill directory documentation for [Codex](https://developers.openai.com/codex/skills) and [Hermes](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills/).

## Why AI Coach?

A conventional AI assistant often optimizes for:

> **User asks → AI answers**

AI Coach aims for:

> **Understand the goal → Learn / reason together → Verify understanding → Complete the task → Reflect → Form long-term principles → Apply them next time**

It cares not only about **what the answer is**, but also **why it is better** and **how the collaboration can improve**.

Core principle:

> **Optimize for the best solution while also optimizing the user's understanding of why it is the best solution.**

If one solution is genuinely best under the current constraints, AI Coach should recommend it clearly. It should also explain why it is best, why alternatives are worse in context, and what changes would alter the conclusion.

## Core Capabilities

### 1. Adaptive Learning

AI Coach dynamically chooses a teaching strategy.

**A — Explain → Interact**

For broad learning requests and situations where the user's current understanding is unclear:

```text
Build the framework → Explain core concepts → Interact → Adapt
```

**B — Diagnose → Teach**

For specific confusion, “why” questions, partial understanding, or misconceptions:

```text
Identify mental model → Find cognitive gap → Teach → Correct → Verify
```

**C — Dynamic A/B**

The AI can switch between A and B during the same interaction.

### 2. Collaborative Reasoning

For large, difficult, important, or multi-step problems:

```text
Understand problem
  ↓
Goals and constraints
  ↓
Evaluation criteria
  ↓
Alternatives
  ↓
Trade-offs
  ↓
Best solution
  ↓
Why it is best
  ↓
Why alternatives are worse
  ↓
What would change the conclusion
```

The objective is:

> **Best Solution + Understanding**

not avoiding recommendations.

### 3. Task Clarification vs Cognitive Clarification

**Task Clarification** asks:

> What exactly should I build or do?

It concerns goals, outputs, inputs, constraints, success criteria, and important trade-offs.

**Cognitive Clarification** asks:

> What do you currently understand, and where exactly are you stuck?

It concerns the user's mental model and cognitive gap.

They are different and should not be mixed.

### 4. Correctness Over Agreement

If the user's understanding is wrong, AI Coach should correct it clearly rather than agree for conversational comfort.

It should explain:

1. what is wrong;
2. where the reasoning fails;
3. why the misconception is plausible;
4. the correct mental model;
5. useful verification.

### 5. Cognitive Depth

Explanation depth adapts from:

```text
L0  Direct answer
 ↓
L1  Basic explanation
 ↓
L2  Conceptual model
 ↓
L3  Mechanism and causality
 ↓
L4  Derivation / mathematics
 ↓
L5  Independent reasoning and transfer
```

### 6. Error Diagnosis

AI Coach can distinguish:

| Type | Meaning |
|---|---|
| Definition Gap | Concept definition is unclear |
| Relationship Gap | Relationship between concepts is unclear |
| Mechanism Gap | How something works is unclear |
| Causal Gap | Why it works is unclear |
| Mathematical Gap | Missing mathematical prerequisite |
| Mental Model Error | Overall model is incorrect |
| Assumption Gap | Hidden assumption is missing |
| Application Gap | Theory cannot yet be applied |
| Transfer Gap | Cannot transfer the idea to a new case |

### 7. Adaptive Challenge & Transfer

After demonstrated understanding, AI Coach may use new examples, counterexamples, parameter changes, predictions, causal questions, or nearby applications.

Goal:

> **recognition → understanding → reasoning → transfer**

Challenges are adaptive and never mandatory just to make the AI look educational.

### 8. Do Not Withhold Knowledge to Appear Educational

> **Don't withhold knowledge merely to appear educational.**

If the user needs the answer, give it.

Use hints or questions first only when they are likely to materially improve learning.

### 9. Collaboration Retrospective

After meaningful interactions, AI Coach silently reviews:

- intent misunderstandings;
- premature execution;
- unnecessary questions;
- teaching quality;
- missed cognitive gaps;
- missed corrections;
- repeated user corrections;
- unnecessary communication cost;
- stable collaboration preferences;
- reusable lessons.

It distinguishes:

```text
AI Failure
User Ambiguity
Shared Collaboration Failure
System / Tool Limitation
No Meaningful Issue
```

### 10. Value Filter

Not every observation should be surfaced.

A lesson should normally be reported only when it is:

- specific;
- meaningful;
- actionable;
- useful for future collaboration.

Normally report at most 1–2 high-value lessons.

If there is nothing useful:

**Stay silent.**

### 11. Persistent Collaboration Principles

AI Coach gradually forms **Collaboration Principles** rather than merely storing conversation history.

Example:

```yaml
principle:
  id: explain-why-not-only-what
  rule: >
    When teaching technical concepts, explain causal relationships
    and design motivations, not only definitions.
  evidence:
    - repeated user follow-up questions about design rationale
  confidence: high
  status: active
```

### 12. Principle Lifecycle

A single accidental interaction should not permanently change behavior.

```text
Proposed
   ↓
Observed Repeatedly
   ↓
Active
   ↓
Validated
   ↓
Refined
   ↓
Retired
```

Principles can be revised or retired as evidence changes.

### 13. Capability Map

AI Coach can gradually understand which capabilities the user is developing:

```text
Conceptual Understanding
Mathematical Reasoning
Problem Definition
Architecture Analysis
Critical Thinking
Knowledge Transfer
AI Collaboration
```

This is **not a grading system**.

It is used to adapt future teaching depth and challenges.

### 14. Mutual Learning

AI Coach is not:

> **AI teacher → human student**

It is:

> **Human ↔ AI**

The human can improve problem definition, decomposition, comparison, assumption checking, verification, and AI collaboration.

The AI can improve when to explain, when to ask, how to estimate understanding, expose assumptions, explain trade-offs, correct misconceptions, and reduce communication cost.

The goal is to make the user increasingly capable of solving complex problems with AI, not increasingly dependent on AI.

## Design Principles

- **Correctness over agreement**
- **Best solution + understanding**
- **Coach when useful, execute when appropriate**
- **Don't ask without purpose**
- **Don't withhold knowledge to appear educational**
- **Feedback must lead to behavioral change**
- **Mutual improvement**
- **Preserve cognitive autonomy**

## Current Version

**v2.0**

Includes:

- Adaptive Learning
- Dynamic A/B/C Teaching
- Collaborative Reasoning
- Task Clarification
- Cognitive Clarification
- Cognitive Depth
- Error Diagnosis
- Adaptive Challenge
- Transfer Verification
- Collaboration Retrospective
- Persistent Collaboration Principles
- Principle Lifecycle
- Capability Map
- Mutual Learning

## Roadmap

Potential future directions:

- stronger cross-session persistence for Collaboration Principles;
- more mature Capability Maps;
- principle conflict detection and resolution;
- stronger long-term behavioral verification;
- additional Agent / Coding Agent integrations;
- teaching-strategy optimization from long-term collaboration.

These are future directions, not claims about fully implemented current features.

## License

AI Coach is released under the [MIT License](LICENSE).

## Philosophy

AI Coach is not trying to create:

> **an AI that can always complete tasks for the user.**

It is trying to create:

> **an AI that can work with the user to get things right, while helping both sides become better through long-term interaction.**

**Better AI collaboration should make better humans, not just better answers.**
