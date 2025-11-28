import unittest

from src.github_client import GitHubClient
from src.llm import LLM
import os
from dotenv import load_dotenv
from src.report_generator import ReportGenerator

load_dotenv()

class TestReportGenerator(unittest.TestCase):
    def test_generate(self):
        # Add test cases for ReportGenerator
        llm = LLM()
        print(os.getenv("GITHUB_TOKEN"))
        github = GitHubClient(os.getenv("GITHUB_TOKEN"))
        updates = github.fetch_updates("langchain-ai/langchain", since="2025-11-28")
        print(updates)

        # file = github.export_daily_progress("langchain-ai/langchain")
        # report_generator= ReportGenerator(llm)
        # report_generator.generate_daily_report(file)
        pass

if __name__ == '__main__':
    unittest.main()
