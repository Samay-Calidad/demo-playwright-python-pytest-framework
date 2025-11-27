import json
import os
import matplotlib.pyplot as plt
from jinja2 import Environment, FileSystemLoader
from datetime import datetime

class ReportManager:
    def __init__(self, report_path='report.json', template_dir='utils', output_dir='.'):
        self.report_path = report_path
        self.template_dir = template_dir
        self.output_dir = output_dir

    def generate_report(self):
        with open(self.report_path, 'r') as f:
            data = json.load(f)

        summary = data['summary']
        tests = []
        for test in data['tests']:
            tests.append({
                'name': test['nodeid'],
                'outcome': test['outcome'],
                'duration': test['call']['duration']
            })

        passed = summary.get('passed', 0)
        failed = summary.get('failed', 0)
        total = summary.get('total', 0)

        self._generate_chart(passed, failed, total)
        
        env = Environment(loader=FileSystemLoader(self.template_dir))
        template = env.get_template('email_template.html')
        
        html_content = template.render(
            total=total,
            passed=passed,
            failed=failed,
            tests=tests,
            timestamp=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        )

        with open(os.path.join(self.output_dir, 'email_report.html'), 'w') as f:
            f.write(html_content)
        
        return html_content

    def _generate_chart(self, passed, failed, total):
        labels = ['Passed', 'Failed']
        sizes = [passed, failed]
        colors = ['#27ae60', '#c0392b']
        
        # Filter out zero values
        labels = [l for l, s in zip(labels, sizes) if s > 0]
        colors = [c for c, s in zip(colors, sizes) if s > 0]
        sizes = [s for s in sizes if s > 0]

        if not sizes:
             return

        plt.figure(figsize=(6, 6))
        plt.pie(sizes, labels=labels, colors=colors, autopct='%1.1f%%', startangle=140)
        plt.axis('equal')
        plt.title('Test Execution Summary')
        plt.savefig(os.path.join(self.output_dir, 'summary_chart.png'))
        plt.close()
