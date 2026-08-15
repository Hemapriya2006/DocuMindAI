from aiEngine import generate_report
from reportGenerator import createReport


print("\n")
print("=" * 70)
print("DOCUMIND - GENERATING REPORT")
print("=" * 70)

report = generate_report()

print("\nAI generation completed.")

createReport(
    report,
    "DocuMindReport.docx"
)

print("\n")
print("=" * 70)
print("DOCUMIND - REPORT GENERATION COMPLETE")
print("=" * 70)