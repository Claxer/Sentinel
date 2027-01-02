import csv
from datetime import datetime


class ReportManager:
    def __init__(self):
        self.report_time = None

    def _get_report_time(self):
        """Return a fresh timestamp for each exported report."""
        self.report_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        return self.report_time

    def export_system_report(self, file_path, metrics):
        """Export current system metrics to a CSV file."""
        report_time = self._get_report_time()

        with open(file_path, "w", newline="", encoding="utf-8-sig") as file:
            writer = csv.writer(file)

            writer.writerow(["SENTINEL SYSTEM REPORT"])
            writer.writerow(["Report Generated", report_time])
            writer.writerow([])
            writer.writerow(["Metric", "Value"])

            for key, value in metrics.items():
                readable_name = key.replace("_", " ").title()
                writer.writerow([readable_name, value])

        return file_path

    def export_process_report(self, file_path, processes):
        """Export the current process list to a CSV file."""
        report_time = self._get_report_time()

        with open(file_path, "w", newline="", encoding="utf-8-sig") as file:
            writer = csv.writer(file)

            writer.writerow(["SENTINEL PROCESS REPORT"])
            writer.writerow(["Report Generated", report_time])
            writer.writerow([])

            if processes:
                headers = list(processes[0].keys())
                writer.writerow(headers)

                for process in processes:
                    writer.writerow([
                        process.get(header, "")
                        for header in headers
                    ])
            else:
                writer.writerow(["No process information available"])

        return file_path


    def export_alert_report(self, file_path, alerts, status="Recorded"):
        """Export active alerts or alert history to a CSV file."""
        report_time = self._get_report_time()

        with open(file_path, "w", newline="", encoding="utf-8-sig") as file:
            writer = csv.writer(file)

            writer.writerow(["SENTINEL ALERT REPORT"])
            writer.writerow(["Report Generated", report_time])
            writer.writerow([])

            fields = [
                "Timestamp",
                "Metric",
                "Title",
                "Description",
                "Severity",
                "Value",
                "Threshold",
                "Status"
            ]

            writer.writerow(fields)

            for alert in alerts:
                writer.writerow([
                    alert.get("timestamp", ""),
                    alert.get("metric", ""),
                    alert.get("name", alert.get("title", "")),
                    alert.get("message", alert.get("description", "")),
                    alert.get("severity", ""),
                    alert.get("value", ""),
                    alert.get("threshold", alert.get("limit", "")),
                    status
                ])

        return file_path
