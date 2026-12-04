def findMissingInformation(projectData):

    missingInformation = []

    technicalDetails = projectData["technical_details"]
    evaluation = projectData["evaluation"]

    if not technicalDetails["algorithm"].strip():
        missingInformation.append("Algorithm")

    if not technicalDetails["model"].strip():
        missingInformation.append("AI/ML Model")

    if not technicalDetails["dataset"].strip():
        missingInformation.append("Dataset")

    if not technicalDetails["dataset_source"].strip():
        missingInformation.append("Dataset Source")

    if not technicalDetails["training_method"].strip():
        missingInformation.append("Training Method")

    if not evaluation["metrics"]:
        missingInformation.append("Evaluation Metrics")

    if not evaluation["accuracy"].strip():
        missingInformation.append("Accuracy")

    if not evaluation["results"].strip():
        missingInformation.append("Experimental Results")

    return missingInformation


def buildFactInformation(projectData):

    technicalDetails = projectData["technical_details"]
    evaluation = projectData["evaluation"]

    confirmedFacts = []

    # ---------------------------------------
    # BASIC PROJECT FACTS
    # ---------------------------------------

    confirmedFacts.append(
        "Project Title: " +
        projectData["project"]["title"]
    )

    confirmedFacts.append(
        "Project Description: " +
        projectData["project"]["description"]
    )
    confirmedFacts.append(
    "Problem Statement: " +
    projectData["project"]["problem_statement"]
)

    confirmedFacts.append(
    "Objectives: " +
    projectData["project"]["objectives"]
)
    confirmedFacts.append(
        "Technologies: " +
        ", ".join(projectData["technologies"])
    )

    # ---------------------------------------
    # TECHNICAL FACTS
    # Only add information if supplied
    # ---------------------------------------

    if technicalDetails["algorithm"].strip():
        confirmedFacts.append(
            "Algorithm: " +
            technicalDetails["algorithm"]
        )

    if technicalDetails["model"].strip():
        confirmedFacts.append(
            "AI/ML Model: " +
            technicalDetails["model"]
        )

    if technicalDetails["dataset"].strip():
        confirmedFacts.append(
            "Dataset: " +
            technicalDetails["dataset"]
        )

    if technicalDetails["dataset_source"].strip():
        confirmedFacts.append(
            "Dataset Source: " +
            technicalDetails["dataset_source"]
        )

    if technicalDetails["training_method"].strip():
        confirmedFacts.append(
            "Training Method: " +
            technicalDetails["training_method"]
        )

    # ---------------------------------------
    # EVALUATION FACTS
    # ---------------------------------------

    if evaluation["metrics"]:
        confirmedFacts.append(
            "Evaluation Metrics: " +
            ", ".join(evaluation["metrics"])
        )

    if evaluation["accuracy"].strip():
        confirmedFacts.append(
            "Accuracy: " +
            evaluation["accuracy"]
        )

    if evaluation["results"].strip():
        confirmedFacts.append(
            "Experimental Results: " +
            evaluation["results"]
        )

    missingInformation = findMissingInformation(projectData)

    return confirmedFacts, missingInformation


def buildMissingInformationText(projectData):

    missingInformation = findMissingInformation(projectData)

    if not missingInformation:
        return ""

    lines = []

    for item in missingInformation:
        lines.append("- " + item)

    return "\n".join(lines)