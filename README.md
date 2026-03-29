# InboxOpsEnv - OpenEnv for Intelligent Email Operations

## Overview

InboxOpsEnv is a real-world simulation environment where AI agents learn to manage enterprise email workflows. The agent must triage, prioritize, and respond to incoming emails under constraints such as urgency, sentiment, and limited decision steps.

This environment is designed to evaluate an agent's ability to perform sequential decision-making, priority reasoning, and resource-aware task execution.

---

## Real-World Relevance

Email triage is a critical workflow across industries:

- Customer support systems
- Technical help desks
- Financial operations
- Internal enterprise communication

InboxOpsEnv simulates real-world challenges where agents must balance urgency, sentiment, and waiting time.

---

## Environment Design

### Observation Space

```json
{
  "emails": [
    {
      "id": "string",
      "subject": "string",
      "category": "billing | technical | general",
      "priority": "low | medium | high",
      "customer_sentiment": "happy | neutral | angry",
      "time_waiting": "int"
    }
  ],
  "agent_capacity": "int",
  "time": "int"
}
```

### Action Space

```json
{
  "action_type": "respond | escalate | ignore",
  "email_id": "string"
}
```

### API

- `reset()` - initialize environment
- `step(action)` - returns next state, reward, done
- `state()` - current state

---

## Tasks

### Easy
Basic email handling with clear priorities.

### Medium
Mixed priorities requiring better decision ordering.

### Hard
Ambiguous emails requiring multi-factor reasoning.

---

## Reward Function

- Correct responses - high reward
- Escalation (technical) - rewarded
- Ignoring important emails - penalty
- Waiting time - small penalty
- Angry customers - higher importance

This ensures dense and meaningful feedback.

---

## Evaluation

Scores are normalized between 0 and 1.

Final Score:

```
Final = 0.25 * Easy + 0.30 * Medium + 0.45 * Hard
```

---

## Baseline Agent

A rule-based agent that:

- Prioritizes high priority emails
- Considers sentiment and delay
- Escalates technical issues

---

## Run with Docker

```bash
docker build -t inbox-env .
docker run inbox-env
```

---

## Project Structure

```
.
├── env.py
├── grader.py
├── baseline_agent.py
├── openenv.yaml
├── Dockerfile
├── requirements.txt
├── tasks/
│   ├── easy.py
│   ├── medium.py
│   └── hard.py
```

---

## Highlights

- Real-world simulation (email operations)
- Multi-task evaluation (easy to hard)
- OpenEnv compliant API
- Dense reward design
- Reproducible scoring

---

## Conclusion

InboxOpsEnv bridges the gap between toy environments and real-world decision-making tasks, enabling meaningful evaluation of intelligent agents.
