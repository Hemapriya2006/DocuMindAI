from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.oxml import OxmlElement
from docx.oxml.ns import qn


def createReport(reportText, fileName="DocuMindReport.docx"):

    document = Document()

    # --------------------------------------------------
    # PAGE SETTINGS
    # --------------------------------------------------

    section = document.sections[0]

    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)

    # --------------------------------------------------
    # DEFAULT FONT
    # --------------------------------------------------

    styles = document.styles

    normalStyle = styles["Normal"]
    normalStyle.font.name = "Times New Roman"
    normalStyle.font.size = Pt(12)

    # --------------------------------------------------
    # COVER PAGE
    # --------------------------------------------------

    paragraph = document.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER

    run = paragraph.add_run("\n\n\n")
    run = paragraph.add_run("PROJECT REPORT")
    run.bold = True
    run.font.name = "Times New Roman"
    run.font.size = Pt(18)

    paragraph = document.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER

    run = paragraph.add_run(
        "\n\nAI-Based Campus Waste Classification System"
    )

    run.bold = True
    run.font.name = "Times New Roman"
    run.font.size = Pt(16)

    paragraph = document.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER

    run = paragraph.add_run(
        "\n\nA Project Report"
        "\n\nSubmitted in partial fulfillment of the requirements"
        "\nfor the award of the degree"
        "\n\nBACHELOR OF ENGINEERING"
        "\n\nCOMPUTER SCIENCE AND ENGINEERING"
    )

    run.font.name = "Times New Roman"
    run.font.size = Pt(12)

    # --------------------------------------------------
    # PAGE BREAK
    # --------------------------------------------------

    document.add_page_break()

    # --------------------------------------------------
    # REPORT CONTENT
    # --------------------------------------------------

    lines = reportText.split("\n")

    for line in lines:

        line = line.strip()

        if not line:
            continue

        # Main heading
        if line.startswith("# "):

            paragraph = document.add_paragraph()
            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER

            run = paragraph.add_run(line[2:].strip())
            run.bold = True
            run.font.name = "Times New Roman"
            run.font.size = Pt(16)

        # Section heading
        elif line.startswith("## "):

            paragraph = document.add_paragraph()

            run = paragraph.add_run(line[3:].strip())
            run.bold = True
            run.font.name = "Times New Roman"
            run.font.size = Pt(14)

        # Numbered/bulleted content
        elif line.startswith("- ") or line[0:2].isdigit() and ". " in line:

            paragraph = document.add_paragraph()

            run = paragraph.add_run(line)
            run.font.name = "Times New Roman"
            run.font.size = Pt(12)

        # Normal paragraph
        else:

            paragraph = document.add_paragraph()

            paragraph.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

            run = paragraph.add_run(line)
            run.font.name = "Times New Roman"
            run.font.size = Pt(12)

    # --------------------------------------------------
    # SAVE DOCUMENT
    # --------------------------------------------------

    document.save(fileName)

    print("\nReport successfully generated!")
    print("File:", fileName)