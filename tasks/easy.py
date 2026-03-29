from env import InboxOpsEnv, Action

def run_easy():
    env = InboxOpsEnv(difficulty="easy")
    obs = env.reset()
    total_reward = 0

    while True:
        if not obs.emails:
            break

        email = obs.emails[0]

        action = Action(
            action_type="respond",
            email_id=email.id
        )

        result = env.step(action)
        total_reward += result.reward

        if result.done:
            break

        obs = result.observation

    return total_reward