import random

def get_random_fingerprint(): """ Generates dynamic browser profiles to avoid pattern detection """ viewports = [{'width': 1920, 'height': 1080}, {'width': 1366, 'height': 768}] user_agents = [ "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36...", "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36..." ]

return {
    "viewport": random.choice(viewports),
    "user_agent": random.choice(user_agents)
}