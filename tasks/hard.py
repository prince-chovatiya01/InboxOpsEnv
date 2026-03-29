from env import InboxOpsEnv, Action

def run_hard():
    env = InboxOpsEnv(difficulty="hard")
    obs = env.reset()
    total_reward = 0

    def score_email(e):
        score = 0
        if e.priority == "high":
            score += 8
        if e.customer_sentiment == "angry":
            score += 5
        if e.time_waiting > 4:
            score += 4
        if e.category == "technical":
            score += 2
        return score

    while True:
        if not obs.emails:
            break

        email = max(obs.emails, key=score_email)

        if email.category == "technical":
            action_type = "escalate"
        else:
            action_type = "respond"

        action = Action(
            action_type=action_type,
            email_id=email.id
        )

        result = env.step(action)
        total_reward += result.reward

        if result.done:
            break

        obs = result.observation

    return total_reward