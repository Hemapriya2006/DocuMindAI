def findMissingInformation(projectData):

    missingInformation = []

    technicalDetails = projectData["technical_details"]
    evaluation = projectData["evaluation"]

    if not technicalDetails["algorithm"]:
        missingInformation.append("Algorithm")

    if not technicalDetails["model"]:
        missingInformation.append("AI/ML Model")

    if not technicalDetails["dataset"]:
        missingInformation.append("Dataset")

    if not technicalDetails["dataset_source"]:
        missingInformation.append("Dataset Source")

    if not evaluation["metrics"]:
        missingInformation.append("Evaluation Metrics")

    if not evaluation["accuracy"]:
        missingInformation.append("Accuracy")

    if not evaluation["results"]:
        missingInformation.append("Experimental Results")

    return missingInformation


def buildFactInformation(projectData):

    missingInformation = findMissingInformation(projectData)

    confirmedFacts = []

    confirmedFacts.append(
        "Project Title: " +
        projectData["project"]["title"]
    )

    confirmedFacts.append(
        "Project Description: " +
        projectData["project"]["description"].strip()
    )

    confirmedFacts.append(
        "Technologies: " +
        ", ".join(projectData["technologies"])
    )

    return confirmedFacts, missingInformation


def buildMissingInformationText(projectData):

    missingInformation = findMissingInformation(projectData)

    if not missingInformation:
        return "No required project information is missing."

    lines = []

    for item in missingInformation:
        lines.append(
            "- " + item +
            ": [INFORMATION REQUIRED]"
        )

    return "\n".join(lines)