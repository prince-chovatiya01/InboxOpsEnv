from typing import List, Literal
from pydantic import BaseModel
import random
import uuid

Priority = Literal["low", "medium", "high"]
Category = Literal["billing", "technical", "general"]
ActionType = Literal["respond", "escalate", "ignore"]


class Email(BaseModel):
    id: str
    subject: str
    category: Category
    priority: Priority
    customer_sentiment: str
    time_waiting: int


class Observation(BaseModel):
    emails: List[Email]
    agent_capacity: int
    time: int


class Action(BaseModel):
    action_type: ActionType
    email_id: str


class StepResult(BaseModel):
    observation: Observation
    reward: float
    done: bool
    info: dict


class InboxOpsEnv:

    def __init__(self, max_steps=20, difficulty="easy", seed=42):
        self.max_steps = max_steps
        self.difficulty = difficulty
        random.seed(seed)
        self.reset()

    def reset(self) -> Observation:
        self.current_step = 0
        self.time = 0
        self.done = False
        self.emails = self._generate_emails()
        return self.state()

    def state(self) -> Observation:
        return Observation(
            emails=self.emails,
            agent_capacity=3,
            time=self.time
        )

    def step(self, action: Action) -> StepResult:
        if self.done:
            return StepResult(
                observation=self.state(),
                reward=0.0,
                done=True,
                info={}
            )

        reward = 0.0
        email = next((e for e in self.emails if e.id == action.email_id), None)

        if not email:
            reward -= 5
        else:
            if action.action_type == "respond":
                if email.priority == "high":
                    reward += 10
                elif email.priority == "medium":
                    reward += 6
                else:
                    reward += 2

                if email.customer_sentiment == "angry":
                    reward += 3

                if email.time_waiting > 4:
                    reward += 2

                self.emails.remove(email)

            elif action.action_type == "escalate":
                if email.category == "technical":
                    reward += 6
                else:
                    reward -= 3

                self.emails.remove(email)

            elif action.action_type == "ignore":
                if email.priority == "high":
                    reward -= 8
                else:
                    reward -= 2

        # reduced penalty
        for e in self.emails:
            e.time_waiting += 1
            reward -= 0.005 * e.time_waiting

        self.current_step += 1
        self.time += 1

        if self.current_step >= self.max_steps or len(self.emails) == 0:
            self.done = True

        return StepResult(
            observation=self.state(),
            reward=reward,
            done=self.done,
            info={}
        )

    def _generate_emails(self):
        if self.difficulty == "easy":
            return [
                Email(id=str(uuid.uuid4()), subject="Payment failed", category="billing", priority="high", customer_sentiment="angry", time_waiting=2),
                Email(id=str(uuid.uuid4()), subject="Need help", category="general", priority="low", customer_sentiment="happy", time_waiting=1),
            ]

        elif self.difficulty == "medium":
            return [
                Email(id=str(uuid.uuid4()), subject="Bug in system", category="technical", priority="medium", customer_sentiment="neutral", time_waiting=3),
                Email(id=str(uuid.uuid4()), subject="Refund request", category="billing", priority="high", customer_sentiment="angry", time_waiting=5),
                Email(id=str(uuid.uuid4()), subject="General query", category="general", priority="low", customer_sentiment="neutral", time_waiting=2),
            ]

        elif self.difficulty == "hard":
            return [
                Email(id=str(uuid.uuid4()), subject="System crash urgent", category="technical", priority="high", customer_sentiment="angry", time_waiting=6),
                Email(id=str(uuid.uuid4()), subject="Delayed refund", category="billing", priority="medium", customer_sentiment="angry", time_waiting=7),
                Email(id=str(uuid.uuid4()), subject="Multiple issues", category="technical", priority="medium", customer_sentiment="neutral", time_waiting=5),
                Email(id=str(uuid.uuid4()), subject="Inquiry", category="general", priority="low", customer_sentiment="happy", time_waiting=2),
            ]