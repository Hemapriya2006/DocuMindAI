from aiEngine import generate_report
from reportGenerator import createReport


# ============================================================
# DOCUMIND REPORT GENERATION TEST
# ============================================================

print("\n")
print("=" * 70)
print("DOCUMIND - GENERATING REPORT")
print("=" * 70)

try:

    report = generate_report()

    # --------------------------------------------------------
    # REPORT GENERATION FAILED COMPLETELY
    # --------------------------------------------------------

    if report is None:

        print("\n" + "=" * 60)
        print("DOCUMIND REPORT GENERATION FAILED")
        print("=" * 60)

        print("\nNo safe report was returned by the report engine.")
        print("Please review the project information and try again.")

    # --------------------------------------------------------
    # REPORT SUCCESSFULLY GENERATED
    # --------------------------------------------------------

    else:

        print("\nAI generation completed.")

        print("\nCreating DOCX report...")

        createReport(
            report,
            "DocuMindReport.docx"
        )

        print("\n" + "=" * 60)
        print("DOCUMIND REPORT GENERATION SUCCESSFUL")
        print("=" * 60)

        print("\nFile generated:")
        print("DocuMindReport.docx")

        print("\nThe report passed the DocuMind factuality protection")
        print("before being sent to the DOCX generator.")

except Exception as error:

    print("\n" + "=" * 60)
    print("DOCUMIND REPORT GENERATION ERROR")
    print("=" * 60)

    print("\nError:")
    print(error)

finally:

    print("\n")
    print("=" * 70)
    print("DOCUMIND - REPORT GENERATION COMPLETE")
    print("=" * 70)