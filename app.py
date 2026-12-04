from flask import Flask, render_template, request, send_file
from aiEngine import generate_report
from reportGenerator import createReport
import os


app = Flask(__name__)


# ============================================================
# HOME PAGE
# ============================================================

@app.route("/", methods=["GET"])
def home():

    return render_template("index.html")


# ============================================================
# GENERATE REPORT
# ============================================================

@app.route("/generate", methods=["POST"])
def generate():

    # --------------------------------------------------------
    # BASIC PROJECT INFORMATION
    # --------------------------------------------------------

    title = request.form.get("title", "").strip()
    description = request.form.get("description", "").strip()
    problem_statement = request.form.get(
        "problem_statement", ""
    ).strip()

    objectives = request.form.get(
        "objectives", ""
    ).strip()

    # --------------------------------------------------------
    # TECHNICAL INFORMATION
    # --------------------------------------------------------

    technologies = request.form.get(
        "technologies", ""
    ).strip()

    algorithm = request.form.get(
        "algorithm", ""
    ).strip()

    model = request.form.get(
        "model", ""
    ).strip()

    dataset = request.form.get(
        "dataset", ""
    ).strip()

    training_method = request.form.get(
        "training_method", ""
    ).strip()

    # --------------------------------------------------------
    # EVALUATION INFORMATION
    # --------------------------------------------------------

    metrics_text = request.form.get(
        "metrics", ""
    ).strip()

    results = request.form.get(
        "results", ""
    ).strip()

    # --------------------------------------------------------
    # REQUIRED FIELD VALIDATION
    # --------------------------------------------------------

    if not title:

        return render_template(
            "index.html",
            error="Project title is required."
        )

    if not description:

        return render_template(
            "index.html",
            error="Project description is required."
        )

    if not problem_statement:

        return render_template(
            "index.html",
            error="Problem statement is required."
        )

    if not objectives:

        return render_template(
            "index.html",
            error="Objectives are required."
        )

    if not technologies:

        return render_template(
            "index.html",
            error="At least one technology is required."
        )

    # --------------------------------------------------------
    # CONVERT TECHNOLOGIES INTO LIST
    # --------------------------------------------------------

    technology_list = [
        technology.strip()
        for technology in technologies.split(",")
        if technology.strip()
    ]

    # --------------------------------------------------------
    # CONVERT METRICS INTO LIST
    # --------------------------------------------------------

    metrics = [
        metric.strip()
        for metric in metrics_text.split(",")
        if metric.strip()
    ]

    # --------------------------------------------------------
    # BUILD PROJECT DATA
    #
    # This structure matches the structure currently used
    # by DocuMindAI's fact validation system.
    # --------------------------------------------------------

    user_project_data = {

        "project": {

            "title": title,

            "description": description,

            "problem_statement": problem_statement,

            "objectives": objectives
        },

        "technologies": technology_list,

        "technical_details": {

            "algorithm": algorithm,

            "model": model,

            "dataset": dataset,
            
            "dataset_source": "",

            "training_method": training_method
        },

        "evaluation": {

            "metrics": metrics,

            "results": results,
            
            "accuracy": "",

    "precision": "",

    "recall": "",

    "f1_score": ""
        }
    }

    # --------------------------------------------------------
    # GENERATE REPORT
    # --------------------------------------------------------

    print("\n")
    print("=" * 70)
    print("DOCUMIND - USER REPORT GENERATION")
    print("=" * 70)

    try:

        report = generate_report(
            user_project_data
        )

    except Exception as error:

        print("\nERROR DURING REPORT GENERATION:")
        print(error)

        return render_template(
            "index.html",
            error=(
                "An error occurred while generating the report. "
                "Please check the terminal for details."
            )
        )

    # --------------------------------------------------------
    # SAFETY FAILURE
    # --------------------------------------------------------

    if report is None:

        return render_template(
            "index.html",
            error=(
                "The report could not pass factuality "
                "protection. Please review the information "
                "provided."
            )
        )

    # --------------------------------------------------------
    # CREATE DOCX
    # --------------------------------------------------------

    output_file = "DocuMindReport.docx"

    try:

        createReport(
            report,
            output_file,
            title
        )

    except Exception as error:

        print("\nERROR CREATING DOCX:")
        print(error)

        return render_template(
            "index.html",
            error=(
                "The report was generated but the DOCX "
                "file could not be created."
            )
        )

    print("\n")
    print("=" * 70)
    print("DOCUMIND REPORT GENERATION SUCCESSFUL")
    print("=" * 70)

    print("\nFile generated:")
    print(output_file)

    print("\n" + "=" * 70)

    # --------------------------------------------------------
    # SEND DOCX TO USER
    # --------------------------------------------------------

    return send_file(
        output_file,
        as_attachment=True,
        download_name="DocuMindReport.docx"
    )


# ============================================================
# RUN APPLICATION
# ============================================================

if __name__ == "__main__":

    app.run(
        debug=True,
        host="127.0.0.1",
        port=5000
    )