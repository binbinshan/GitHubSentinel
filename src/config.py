import json
import os
from dotenv import load_dotenv

# 加载.env文件
load_dotenv()

class Config:
    """
    配置类
    """
    def __init__(self):
        self.update_interval = int(os.getenv('UPDATE_INTERVAL', 86400))
        self.subscriptions_file = os.getenv('SUBSCRIPTIONS_FILE')
        self.slack_webhook_url = os.getenv('NOTIFICATION_SLACK_WEBHOOK_URL')
        self.notification_email = os.getenv('NOTIFICATION_EMAIL')
        self.github_token = os.getenv('GITHUB_TOKEN')
