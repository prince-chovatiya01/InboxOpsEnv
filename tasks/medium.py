from env import InboxOpsEnv, Action

def run_medium():
    env = InboxOpsEnv(difficulty="medium")
    obs = env.reset()
    total_reward = 0

    while True:
        if not obs.emails:
            break

        email = max(
            obs.emails,
            key=lambda e: (e.priority == "high", e.time_waiting)
        )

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