import requests
import re

from projectData import project_data
from factValidator import buildFactInformation
from factValidator import buildMissingInformationText


# ============================================================
# CONFIGURATION
# ============================================================

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen2.5:3b"


# ============================================================
# AI CALL
# ============================================================

def callAI(prompt):

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=180
    )

    response.raise_for_status()

    result = response.json()

    return result.get("response", "").strip()


# ============================================================
# SAFE FALLBACK REPORT
#
# This report does NOT depend on the AI.
# It uses only confirmed project information.
# ============================================================

def createSafeReport(projectData):

    title = projectData["project"]["title"]

    technologies = ", ".join(
        projectData["technologies"]
    )

    report = f"""
Abstract

The project titled "{title}" is an academic project aimed at
developing a system for classifying waste from images and
supporting proper waste segregation. The confirmed
technologies for the project are {technologies}. Detailed
implementation information has not yet been specified.

Introduction

Waste management is an important aspect of maintaining a
clean and sustainable campus environment. Proper segregation
of waste can help improve waste management practices. The
project focuses on the application of artificial intelligence
to support waste classification from images.

Problem Statement

Manual identification and segregation of waste can require
human effort and may lead to incorrect classification. The
project aims to address this problem by developing a system
that can support waste classification from images.

Objectives

1. To develop an AI-based system for waste classification
   from images.

2. To support proper waste segregation in campus
   environments.

3. To develop the system using the confirmed technologies.

4. To provide a basis for further development and evaluation
   of the proposed project.

Existing System

Existing waste segregation practices may involve manual
identification and sorting of waste materials. Such processes
can require human effort and may result in inconsistent
classification.

Proposed System

The proposed system is described as an AI-based system
designed to classify waste from images and support proper
waste segregation.

The confirmed technologies are {technologies}.

Specific information regarding the algorithm, AI or ML model,
dataset, dataset source, training procedure, user interface,
deployment method and detailed implementation has not yet
been provided.

Methodology

[INFORMATION REQUIRED]

The detailed methodology has not yet been specified.
Information regarding the algorithm, model, dataset,
training method and evaluation procedure is required before
these implementation details can be documented.

Expected Results

[INFORMATION REQUIRED]

Experimental results and numerical evaluation values have
not yet been provided. Therefore, no accuracy, precision,
recall, F1-score or other numerical performance values are
reported.

Conclusion

The {title} project aims to support proper waste segregation
by classifying waste from images. The project currently has
confirmed information regarding its purpose and technologies,
while several implementation and evaluation details remain
to be specified.

Future Scope

Future work could include specifying the technical
methodology, selecting and documenting an appropriate model,
preparing a suitable dataset, conducting experiments and
evaluating the developed system. These are future
possibilities and are not considered implemented features
of the current project.
"""

    return report.strip()


# ============================================================
# HELPER
# ============================================================

def isFuturePossibility(sentence):

    futurePatterns = [

        r"\bfuture work could\b",
        r"\bfuture work may\b",
        r"\bfuture work might\b",

        r"\bfuture versions may\b",
        r"\bfuture versions might\b",

        r"\ban extension could\b",
        r"\ban extension may\b",
        r"\ban extension might\b",

        r"\bfuture scope\b",

        r"\bcould explore\b",
        r"\bcould involve\b",
        r"\bcould include\b",
        r"\bcould be developed\b",
        r"\bcould be implemented\b",

        r"\bmay consider\b",
        r"\bmay include\b",
        r"\bmay involve\b",
        r"\bmay be developed\b",
        r"\bmay be implemented\b",

        r"\bmight consider\b",
        r"\bmight include\b",
        r"\bmight involve\b",

        r"\bcan be explored in future\b",
        r"\bin future\b",
        r"\bin future work\b",
        r"\bfor future work\b"
    ]

    for pattern in futurePatterns:

        if re.search(
            pattern,
            sentence,
            re.IGNORECASE
        ):
            return True

    return False


# ============================================================
# SENTENCE HELPERS
# ============================================================

def splitSentences(text):

    return re.split(
        r"(?<=[.!?])\s+",
        text
    )


def containsPattern(text, patterns):

    for pattern in patterns:

        if re.search(
            pattern,
            text,
            re.IGNORECASE
        ):
            return True

    return False


# ============================================================
# UNSUPPORTED PROJECT-SPECIFIC CLAIM DETECTION
#
# IMPORTANT:
#
# The original factuality protection is preserved.
# Additional patterns are added to catch:
#
# - would be used
# - could be gathered outside future scope
# - has been trained
# - once trained
# - must be gathered
# - web interface claims
# - upload implementation claims
# - unsupported performance claims
# ============================================================

def checkForUnsupportedClaims(reportText, projectData):

    technicalDetails = projectData["technical_details"]
    evaluation = projectData["evaluation"]

    problems = []

    text = reportText.lower()

    sentences = splitSentences(reportText)

    # ========================================================
    # MISSING ALGORITHM
    # ========================================================

    if not technicalDetails["algorithm"].strip():

        algorithmPatterns = [

            r"\b(?:uses|use|using|utilizes|utilize|employs|employ|implements|implemented using|based on)\s+(?:a\s+)?cnn\b",

            r"\b(?:uses|use|using|utilizes|utilize|employs|employ|implements|implemented using|based on)\s+(?:a\s+)?rnn\b",

            r"\b(?:uses|use|using|utilizes|utilize|employs|employ|implements|implemented using|based on)\s+(?:a\s+)?svm\b",

            r"\b(?:uses|use|using|utilizes|utilize|employs|employ|implements|implemented using|based on)\s+(?:a\s+)?random forest\b",

            r"\b(?:uses|use|using|utilizes|utilize|employs|employ|implements|implemented using|based on)\s+(?:a\s+)?decision tree\b",

            r"\b(?:uses|use|using|utilizes|utilize|employs|employ|implements|implemented using|based on)\s+(?:a\s+)?k[- ]?nn\b",

            r"\b(?:uses|use|using|utilizes|utilize|employs|employ|implements|implemented using|based on)\s+(?:a\s+)?naive bayes\b",

            r"\b(?:will use|will utilize|will employ|will implement|would use|would utilize|would employ|would implement)\s+(?:a\s+)?(?:cnn|rnn|svm|random forest|decision tree|k[- ]?nn|naive bayes)\b"
        ]

        for pattern in algorithmPatterns:

            if re.search(
                pattern,
                text,
                re.IGNORECASE
            ):

                problems.append(
                    "Unsupported algorithm: " + pattern
                )

    # ========================================================
    # MISSING AI / ML MODEL
    # ========================================================

    if not technicalDetails["model"].strip():

        modelPatterns = [

            r"\b(?:uses|use|using|utilizes|utilize|employs|employ|implements|implemented using|based on)\s+(?:a\s+)?resnet\b",

            r"\b(?:uses|use|using|utilizes|utilize|employs|employ|implements|implemented using|based on)\s+(?:a\s+)?vgg\b",

            r"\b(?:uses|use|using|utilizes|utilize|employs|employ|implements|implemented using|based on)\s+(?:a\s+)?inception\b",

            r"\b(?:uses|use|using|utilizes|utilize|employs|employ|implements|implemented using|based on)\s+(?:a\s+)?mobilenet\b",

            r"\b(?:uses|use|using|utilizes|utilize|employs|employ|implements|implemented using|based on)\s+(?:a\s+)?yolo\b",

            r"\b(?:uses|use|using|utilizes|utilize|employs|employ|implements|implemented using|based on)\s+(?:a\s+)?bert\b",

            r"\b(?:uses|use|using|utilizes|utilize|employs|employ|implements|implemented using|based on)\s+(?:a\s+)?lstm\b",

            r"\b(?:uses|use|using|utilizes|utilize|employs|employ|implements|implemented using|based on)\s+(?:a\s+)?transformer\b",

            r"\b(?:will use|will utilize|will employ|will implement|would use|would utilize|would employ|would implement)\s+(?:a\s+)?(?:resnet|vgg|inception|mobilenet|yolo|bert|lstm|transformer)\b"
        ]

        for pattern in modelPatterns:

            if re.search(
                pattern,
                text,
                re.IGNORECASE
            ):

                problems.append(
                    "Unsupported AI/ML model: " + pattern
                )

    # ========================================================
    # GENERIC MACHINE LEARNING MODEL CLAIM
    # ========================================================

    if not technicalDetails["model"].strip():

        genericModelPatterns = [

            r"\bthe system uses machine learning models\b",

            r"\bthe system will use machine learning models\b",

            r"\bthe system would use machine learning models\b",

            r"\bthe system utilizes machine learning models\b",

            r"\bthe system will utilize machine learning models\b",

            r"\bthe proposed system uses machine learning models\b",

            r"\bthe proposed system will use machine learning models\b",

            r"\bthe model will be trained\b",

            r"\bthe model was trained\b",

            r"\bthe model is trained\b",

            r"\bthe model has been trained\b",

            r"\bthe model would be trained\b",

            r"\bthe ai model will be trained\b",

            r"\bthe ml model will be trained\b",

            r"\bthe system will use an ai model\b",

            r"\bthe system will use an ml model\b",

            r"\bai model and dataset\b",

            r"\btrained ai model\b",

            r"\btrained machine learning model\b",

            r"\btrained ml model\b",

            r"\bonce the model has been trained\b",

            r"\bonce the model is trained\b",

            r"\bafter the model has been trained\b"
        ]

        for pattern in genericModelPatterns:

            if re.search(
                pattern,
                text,
                re.IGNORECASE
            ):

                problems.append(
                    "Unsupported model claim: " + pattern
                )

    # ========================================================
    # MISSING DATASET
    # ========================================================

    if not technicalDetails["dataset"].strip():

        datasetPatterns = [

            r"\btrained on a dataset\b",
            r"\btrained on the dataset\b",
            r"\busing the dataset\b",
            r"\busing a dataset\b",

            r"\bthe dataset will be\b",
            r"\ba dataset will be\b",

            r"\bdataset will be collected\b",
            r"\bdataset will be prepared\b",
            r"\bdataset will be used\b",

            r"\bdataset must be collected\b",
            r"\bdataset must be gathered\b",
            r"\bdataset needs to be collected\b",
            r"\bdataset needs to be gathered\b",

            r"\bthe dataset is used\b",
            r"\bthe system uses a dataset\b",
            r"\bthe system will use a dataset\b",
            r"\bthe system would use a dataset\b",
            r"\bthe system uses the dataset\b",
            r"\bthe system will use the dataset\b",

            r"\bdataset contains\b",
            r"\bdataset consists of\b",
            r"\bdataset includes\b",

            r"\ba dataset containing\b",
            r"\ba dataset consisting of\b",
            r"\ba dataset including\b",

            r"\bimages were collected for training\b",
            r"\bimages will be collected for training\b",
            r"\bimages would be collected for training\b",

            r"\bimages will be used for training\b",
            r"\bimages would be used for training\b",

            r"\bthe dataset has been collected\b",
            r"\bthe dataset was collected\b",

            r"\bthe dataset has been prepared\b",
            r"\bthe dataset was prepared\b"
        ]

        for pattern in datasetPatterns:

            if re.search(
                pattern,
                text,
                re.IGNORECASE
            ):

                problems.append(
                    "Unsupported dataset claim: " + pattern
                )

    # ========================================================
    # MISSING TRAINING METHOD
    # ========================================================

    if not technicalDetails["training_method"].strip():

        trainingPatterns = [

            r"\bthe model was trained\b",
            r"\bthe model is trained\b",
            r"\bthe model will be trained\b",
            r"\bthe model will train\b",
            r"\bthe model has been trained\b",
            r"\bthe model had been trained\b",
            r"\bthe model would be trained\b",

            r"\bthe system was trained\b",
            r"\bthe system is trained\b",
            r"\bthe system will be trained\b",
            r"\bthe system will train\b",

            r"\btrained using\b",
            r"\btraining method will be\b",
            r"\btraining method would be\b",
            r"\btraining process will\b",
            r"\btraining procedure will\b",

            r"\bthe training method uses\b",
            r"\bthe training method will use\b",

            r"\btransfer learning was used\b",
            r"\btransfer learning will be used\b",
            r"\btransfer learning would be used\b",

            r"\bfine[- ]tuning was used\b",
            r"\bfine[- ]tuning will be used\b",
            r"\bfine[- ]tuning would be used\b",

            r"\bonce the model has been trained\b",
            r"\bonce the model is trained\b",
            r"\bafter the model has been trained\b"
        ]

        for pattern in trainingPatterns:

            if re.search(
                pattern,
                text,
                re.IGNORECASE
            ):

                problems.append(
                    "Unsupported training claim: " + pattern
                )

    # ========================================================
    # MISSING EVALUATION METRICS
    # ========================================================

    if not evaluation["metrics"]:

        metricPatterns = [

            r"\bevaluated using accuracy\b",
            r"\bevaluated using precision\b",
            r"\bevaluated using recall\b",
            r"\bevaluated using f1[- ]score\b",

            r"\bevaluated using the accuracy\b",
            r"\bevaluated using the precision\b",

            r"\bperformance was measured using accuracy\b",
            r"\bperformance was measured using precision\b",
            r"\bperformance was measured using recall\b",
            r"\bperformance was measured using f1[- ]score\b",

            r"\bevaluation metrics (?:are|will be|include|would be)\s+(?:accuracy|precision|recall|f1[- ]score)\b",

            r"\bevaluation metric (?:is|will be|would be)\s+(?:accuracy|precision|recall|f1[- ]score)\b",

            r"\bmetrics (?:are|will be|would be)\s+(?:accuracy|precision|recall|f1[- ]score)\b",

            r"\bmetrics (?:include|will include|would include)\s+(?:accuracy|precision|recall|f1[- ]score)\b",

            r"\b(?:evaluated|tested|measured) (?:using|with|by)\s+(?:accuracy|precision|recall|f1[- ]score)\b",

            r"\bthe system will be evaluated using\b",
            r"\bthe model will be evaluated using\b"
        ]

        for pattern in metricPatterns:

            if re.search(
                pattern,
                text,
                re.IGNORECASE
            ):

                problems.append(
                    "Unsupported evaluation metric: " + pattern
                )

    # ========================================================
    # MISSING EXPERIMENTAL RESULTS
    # ========================================================

    if not evaluation["results"].strip():

        resultPatterns = [

            r"\bachieved\s+\d+(?:\.\d+)?\s*%\s+accuracy\b",
            r"\bachieved\s+\d+(?:\.\d+)?\s*%\b",

            r"\bobtained\s+\d+(?:\.\d+)?\s*%\b",
            r"\brecorded\s+\d+(?:\.\d+)?\s*%\b",
            r"\breported\s+\d+(?:\.\d+)?\s*%\b",

            r"\baccuracy of\s+\d+(?:\.\d+)?\s*%\b",
            r"\bprecision of\s+\d+(?:\.\d+)?\s*%\b",
            r"\brecall of\s+\d+(?:\.\d+)?\s*%\b",
            r"\bf1[- ]score of\s+\d+(?:\.\d+)?\s*%\b",

            r"\bexperimental results show\b",
            r"\bexperimental results demonstrate\b",

            r"\bresults show that the system\b",
            r"\bresults demonstrate that the system\b",

            r"\bthe system achieved\b",
            r"\bthe model achieved\b",

            r"\bhigh accuracy\b",
            r"\bhighly accurate\b",
            r"\brobust system\b",
            r"\brobust ai\b",
            r"\breliable system\b",
            r"\befficient system\b",
            r"\bhighly efficient\b"
        ]

        for pattern in resultPatterns:

            if re.search(
                pattern,
                text,
                re.IGNORECASE
            ):

                problems.append(
                    "Unsupported experimental/performance claim: "
                    + pattern
                )

    # ========================================================
    # UNSUPPORTED IMPLEMENTED FEATURES
    # ========================================================

    unsupportedFeaturePatterns = [

        r"\bthe system provides real[- ]time feedback\b",
        r"\bthe system provides real[- ]time monitoring\b",

        r"\bthe system supports real[- ]time feedback\b",
        r"\bthe system supports real[- ]time monitoring\b",

        r"\bthe system uses sensors?\b",
        r"\bthe system includes sensors?\b",

        r"\bthe system uses a mobile app\b",
        r"\bthe system includes a mobile application\b",

        r"\bthe system uses iot\b",
        r"\bthe system includes iot\b",

        r"\bthe system uses a rest api\b",
        r"\bthe system includes api integration\b",
        r"\bthe system uses api integration\b",

        r"\bflask.*web interface\b",
        r"\bflask.*web application\b",
        r"\bweb interface.*flask\b",

        r"\bweb interface for uploading\b",
        r"\binterface for uploading\b",
        r"\busers can upload\b",
        r"\busers will upload\b",
        r"\busers would upload\b",

        r"\bimage upload functionality\b",
        r"\bimage upload feature\b",

        r"\bthe system accepts images\b",
        r"\bthe system receives images\b",
        r"\bthe system processes uploaded images\b",

        r"\bthe system provides a classified result\b",
        r"\bthe system provides classification results\b",
        r"\bthe system displays classification results\b"
    ]

    for pattern in unsupportedFeaturePatterns:

        if re.search(
            pattern,
            text,
            re.IGNORECASE
        ):

            problems.append(
                "Unsupported feature: " + pattern
            )

    # ========================================================
    # GENERIC UNSUPPORTED IMPLEMENTATION CLAIMS
    #
    # Future-scope sentences are ignored.
    # ========================================================

    for sentence in sentences:

        sentenceClean = sentence.strip()

        if not sentenceClean:
            continue

        if isFuturePossibility(sentenceClean):
            continue

        implementationPatterns = [

            r"\bthe system will use\b",
            r"\bthe system would use\b",

            r"\bthe system will utilize\b",
            r"\bthe system would utilize\b",

            r"\bthe system will employ\b",
            r"\bthe system would employ\b",

            r"\bthe system will integrate\b",
            r"\bthe system would integrate\b",

            r"\bthe system will implement\b",
            r"\bthe system would implement\b",

            r"\bthe system will be trained\b",
            r"\bthe system would be trained\b",

            r"\bthe system will be evaluated\b",
            r"\bthe system would be evaluated\b",

            r"\bthe proposed system will use\b",
            r"\bthe proposed system would use\b",

            r"\bthe proposed system will utilize\b",
            r"\bthe proposed system would utilize\b",

            r"\bthe proposed system will employ\b",
            r"\bthe proposed system would employ\b",

            r"\bthe proposed system will integrate\b",
            r"\bthe proposed system would integrate\b",

            r"\bthe proposed system will implement\b",
            r"\bthe proposed system would implement\b",

            r"\bpython would be used for developing\b",
            r"\bpython will be used for developing\b",

            r"\bpython would be used to develop\b",
            r"\bpython will be used to develop\b",

            r"\bflask would be used for\b",
            r"\bflask will be used for\b",

            r"\bflask would be used to\b",
            r"\bflask will be used to\b"
        ]

        for pattern in implementationPatterns:

            if re.search(
                pattern,
                sentenceClean,
                re.IGNORECASE
            ):

                problems.append(
                    "Unsupported implementation claim: "
                    + sentenceClean
                )

                break

    return problems


# ============================================================
# DETERMINISTIC SAFETY CORRECTION
#
# IMPORTANT:
# Existing correction logic is preserved and strengthened.
# ============================================================

def applySafetyCorrection(reportText, projectData):

    corrected = reportText

    # ========================================================
    # REMOVE MARKDOWN
    # ========================================================

    corrected = corrected.replace("**", "")

    corrected = re.sub(
        r"^#{1,6}\s*",
        "",
        corrected,
        flags=re.MULTILINE
    )

    # ========================================================
    # REMOVE UNSUPPORTED ALGORITHMS
    # ========================================================

    if not projectData["technical_details"]["algorithm"].strip():

        corrected = re.sub(
            r"\b(?:CNN|RNN|SVM|Random Forest|Decision Tree|K-NN|Naive Bayes)\b",
            "[INFORMATION REQUIRED]",
            corrected,
            flags=re.IGNORECASE
        )

    # ========================================================
    # REMOVE UNSUPPORTED MODELS
    # ========================================================

    if not projectData["technical_details"]["model"].strip():

        corrected = re.sub(
            r"\b(?:ResNet|VGG|Inception|MobileNet|YOLO|BERT|LSTM|Transformer)\b",
            "[INFORMATION REQUIRED]",
            corrected,
            flags=re.IGNORECASE
        )

    # ========================================================
    # REMOVE UNSUPPORTED GENERIC MODEL CLAIMS
    # ========================================================

    if not projectData["technical_details"]["model"].strip():

        genericModelSentences = [

            r"[^.]*the system uses machine learning models[^.]*\.",

            r"[^.]*the system will use machine learning models[^.]*\.",

            r"[^.]*the system would use machine learning models[^.]*\.",

            r"[^.]*the system utilizes machine learning models[^.]*\.",

            r"[^.]*the system will utilize machine learning models[^.]*\.",

            r"[^.]*the proposed system uses machine learning models[^.]*\.",

            r"[^.]*the proposed system will use machine learning models[^.]*\.",

            r"[^.]*the model will be trained[^.]*\.",

            r"[^.]*the model was trained[^.]*\.",

            r"[^.]*the model is trained[^.]*\.",

            r"[^.]*the model has been trained[^.]*\.",

            r"[^.]*the model would be trained[^.]*\.",

            r"[^.]*the ai model will be trained[^.]*\.",

            r"[^.]*the ml model will be trained[^.]*\.",

            r"[^.]*trained ai model[^.]*\.",

            r"[^.]*trained machine learning model[^.]*\.",

            r"[^.]*once the model has been trained[^.]*\.",

            r"[^.]*once the model is trained[^.]*\.",

            r"[^.]*after the model has been trained[^.]*\."
        ]

        for pattern in genericModelSentences:

            corrected = re.sub(
                pattern,
                "[INFORMATION REQUIRED].",
                corrected,
                flags=re.IGNORECASE
            )

    # ========================================================
    # REMOVE UNSUPPORTED DATASET CLAIMS
    # ========================================================

    if not projectData["technical_details"]["dataset"].strip():

        datasetSentencePatterns = [

            r"[^.]*trained on a dataset[^.]*\.",

            r"[^.]*trained on the dataset[^.]*\.",

            r"[^.]*using a dataset[^.]*\.",

            r"[^.]*the dataset will be[^.]*\.",

            r"[^.]*a dataset will be[^.]*\.",

            r"[^.]*dataset will be collected[^.]*\.",

            r"[^.]*dataset will be prepared[^.]*\.",

            r"[^.]*dataset will be used[^.]*\.",

            r"[^.]*dataset must be collected[^.]*\.",

            r"[^.]*dataset must be gathered[^.]*\.",

            r"[^.]*dataset needs to be collected[^.]*\.",

            r"[^.]*dataset needs to be gathered[^.]*\.",

            r"[^.]*the dataset uses[^.]*\.",

            r"[^.]*the system uses a dataset[^.]*\.",

            r"[^.]*the system will use a dataset[^.]*\.",

            r"[^.]*the system would use a dataset[^.]*\.",

            r"[^.]*the dataset has been collected[^.]*\.",

            r"[^.]*the dataset was collected[^.]*\.",

            r"[^.]*the dataset has been prepared[^.]*\.",

            r"[^.]*the dataset was prepared[^.]*\.",

            r"[^.]*a dataset containing[^.]*\.",

            r"[^.]*a dataset consisting of[^.]*\.",

            r"[^.]*a dataset including[^.]*\.",

            r"[^.]*images will be collected for training[^.]*\.",

            r"[^.]*images would be collected for training[^.]*\.",

            r"[^.]*images will be used for training[^.]*\.",

            r"[^.]*images would be used for training[^.]*\."
        ]

        for pattern in datasetSentencePatterns:

            corrected = re.sub(
                pattern,
                "[INFORMATION REQUIRED].",
                corrected,
                flags=re.IGNORECASE
            )

    # ========================================================
    # REMOVE UNSUPPORTED TRAINING CLAIMS
    # ========================================================

    if not projectData["technical_details"]["training_method"].strip():

        trainingSentencePatterns = [

            r"[^.]*the model was trained[^.]*\.",

            r"[^.]*the model is trained[^.]*\.",

            r"[^.]*the model will be trained[^.]*\.",

            r"[^.]*the model would be trained[^.]*\.",

            r"[^.]*the model has been trained[^.]*\.",

            r"[^.]*the system was trained[^.]*\.",

            r"[^.]*the system is trained[^.]*\.",

            r"[^.]*the system will be trained[^.]*\.",

            r"[^.]*the system would be trained[^.]*\.",

            r"[^.]*trained using[^.]*\.",

            r"[^.]*training method will be[^.]*\.",

            r"[^.]*training method would be[^.]*\.",

            r"[^.]*training process will[^.]*\.",

            r"[^.]*training procedure will[^.]*\.",

            r"[^.]*transfer learning was used[^.]*\.",

            r"[^.]*transfer learning will be used[^.]*\.",

            r"[^.]*transfer learning would be used[^.]*\.",

            r"[^.]*fine[- ]tuning was used[^.]*\.",

            r"[^.]*fine[- ]tuning will be used[^.]*\.",

            r"[^.]*fine[- ]tuning would be used[^.]*\.",

            r"[^.]*once the model has been trained[^.]*\.",

            r"[^.]*once the model is trained[^.]*\.",

            r"[^.]*after the model has been trained[^.]*\."
        ]

        for pattern in trainingSentencePatterns:

            corrected = re.sub(
                pattern,
                "[INFORMATION REQUIRED].",
                corrected,
                flags=re.IGNORECASE
            )

    # ========================================================
    # REMOVE UNSUPPORTED EVALUATION CLAIMS
    # ========================================================

    if not projectData["evaluation"]["metrics"]:

        metricSentencePatterns = [

            r"[^.]*evaluation metrics (?:are|will be|include|would be)[^.]*\.",

            r"[^.]*evaluation metric (?:is|will be|would be)[^.]*\.",

            r"[^.]*metrics (?:are|will be|include|will include|would include)[^.]*\.",

            r"[^.]*evaluated using accuracy[^.]*\.",

            r"[^.]*evaluated using precision[^.]*\.",

            r"[^.]*evaluated using recall[^.]*\.",

            r"[^.]*evaluated using f1[- ]score[^.]*\.",

            r"[^.]*performance was measured using[^.]*\."
        ]

        for pattern in metricSentencePatterns:

            corrected = re.sub(
                pattern,
                "[INFORMATION REQUIRED].",
                corrected,
                flags=re.IGNORECASE
            )

    # ========================================================
    # REMOVE UNSUPPORTED NUMERICAL RESULTS
    # ========================================================

    if not projectData["evaluation"]["results"].strip():

        corrected = re.sub(
            r"[^.]*\b(?:achieved|obtained|recorded|reported)\s+\d+(?:\.\d+)?\s*%[^.]*\.",
            "[INFORMATION REQUIRED].",
            corrected,
            flags=re.IGNORECASE
        )

        corrected = re.sub(
            r"[^.]*\baccuracy of\s+\d+(?:\.\d+)?\s*%[^.]*\.",
            "[INFORMATION REQUIRED].",
            corrected,
            flags=re.IGNORECASE
        )

        # Unsupported qualitative performance claims

        corrected = re.sub(
            r"[^.]*\b(?:high accuracy|highly accurate|robust system|robust ai|reliable system|efficient system|highly efficient)\b[^.]*\.",
            "[INFORMATION REQUIRED].",
            corrected,
            flags=re.IGNORECASE
        )

    # ========================================================
    # REMOVE UNSUPPORTED IMPLEMENTED FEATURES
    # ========================================================

    featurePatterns = [

        r"[^.]*the system provides real[- ]time feedback[^.]*\.",

        r"[^.]*the system provides real[- ]time monitoring[^.]*\.",

        r"[^.]*the system supports real[- ]time feedback[^.]*\.",

        r"[^.]*the system supports real[- ]time monitoring[^.]*\.",

        r"[^.]*the system uses sensors?[^.]*\.",

        r"[^.]*the system includes sensors?[^.]*\.",

        r"[^.]*the system uses a mobile app[^.]*\.",

        r"[^.]*the system includes a mobile application[^.]*\.",

        r"[^.]*the system uses iot[^.]*\.",

        r"[^.]*the system includes iot[^.]*\.",

        r"[^.]*the system uses a rest api[^.]*\.",

        r"[^.]*the system includes api integration[^.]*\.",

        r"[^.]*the system uses api integration[^.]*\.",

        r"[^.]*flask.*web interface[^.]*\.",

        r"[^.]*flask.*web application[^.]*\.",

        r"[^.]*web interface.*flask[^.]*\.",

        r"[^.]*web interface for uploading[^.]*\.",

        r"[^.]*interface for uploading[^.]*\.",

        r"[^.]*users can upload[^.]*\.",

        r"[^.]*users will upload[^.]*\.",

        r"[^.]*users would upload[^.]*\.",

        r"[^.]*image upload functionality[^.]*\.",

        r"[^.]*image upload feature[^.]*\.",

        r"[^.]*the system accepts images[^.]*\.",

        r"[^.]*the system receives images[^.]*\.",

        r"[^.]*the system processes uploaded images[^.]*\.",

        r"[^.]*the system provides a classified result[^.]*\.",

        r"[^.]*the system provides classification results[^.]*\.",

        r"[^.]*the system displays classification results[^.]*\."
    ]

    for pattern in featurePatterns:

        corrected = re.sub(
            pattern,
            "[INFORMATION REQUIRED].",
            corrected,
            flags=re.IGNORECASE
        )

    # ========================================================
    # REMOVE UNSUPPORTED "WILL USE / WOULD USE" CLAIMS
    #
    # Future-scope sentences are preserved.
    # ========================================================

    lines = corrected.split("\n")

    safeLines = []

    implementationPatterns = [

        r"\bthe system will use\b",
        r"\bthe system would use\b",

        r"\bthe system will utilize\b",
        r"\bthe system would utilize\b",

        r"\bthe system will employ\b",
        r"\bthe system would employ\b",

        r"\bthe system will integrate\b",
        r"\bthe system would integrate\b",

        r"\bthe system will implement\b",
        r"\bthe system would implement\b",

        r"\bthe proposed system will use\b",
        r"\bthe proposed system would use\b",

        r"\bthe proposed system will utilize\b",
        r"\bthe proposed system would utilize\b",

        r"\bthe proposed system will employ\b",
        r"\bthe proposed system would employ\b",

        r"\bthe proposed system will integrate\b",
        r"\bthe proposed system would integrate\b",

        r"\bthe proposed system will implement\b",
        r"\bthe proposed system would implement\b",

        r"\bpython would be used for developing\b",
        r"\bpython will be used for developing\b",

        r"\bpython would be used to develop\b",
        r"\bpython will be used to develop\b",

        r"\bflask would be used for\b",
        r"\bflask will be used for\b",

        r"\bflask would be used to\b",
        r"\bflask will be used to\b"
    ]

    for line in lines:

        stripped = line.strip()

        if not stripped:

            safeLines.append(line)
            continue

        if isFuturePossibility(stripped):

            safeLines.append(line)
            continue

        containsUnsupported = False

        for pattern in implementationPatterns:

            if re.search(
                pattern,
                stripped,
                re.IGNORECASE
            ):

                containsUnsupported = True
                break

        if containsUnsupported:

            safeLines.append(
                "[INFORMATION REQUIRED]"
            )

        else:

            safeLines.append(line)

    corrected = "\n".join(safeLines)

    return corrected.strip()
# ============================================================
# CLEANUP CORRECTED REPORT
#
# This does NOT change factuality protection.
# It only removes repeated replacement markers and
# unnecessary blank lines.
# ============================================================

def cleanCorrectedReport(reportText):

    # Replace repeated INFORMATION REQUIRED markers
    reportText = re.sub(
        r"(?:\[INFORMATION REQUIRED\][\s.]*){2,}",
        "[INFORMATION REQUIRED].",
        reportText,
        flags=re.IGNORECASE
    )

    # Remove spaces before punctuation
    reportText = re.sub(
        r"\s+([.,;:])",
        r"\1",
        reportText
    )

    # Remove repeated blank lines
    reportText = re.sub(
        r"\n\s*\n\s*\n+",
        "\n\n",
        reportText
    )

    return reportText.strip()


# ============================================================
# GENERATE REPORT
# ============================================================

def generate_report(input_project_data=None):

    current_project_data = (
        input_project_data
        if input_project_data is not None
        else project_data
    )

    # ========================================================
    # BUILD FACT INFORMATION
    # ========================================================

    confirmedFacts, missingInformation = buildFactInformation(
        current_project_data
    )

    missingInformationText = buildMissingInformationText(
        current_project_data
    )

    confirmedFactsText = "\n".join(
        "- " + fact
        for fact in confirmedFacts
    )

    # ========================================================
    # CONFIRMED TECHNOLOGIES
    # ========================================================

    confirmedTechnologies = ", ".join(
        current_project_data.get(
            "technologies",
            []
        )
    )

    # ========================================================
    # AI PROMPT
    # ========================================================

    prompt = f"""
You are DocuMind, an academic documentation assistant.

Generate an academic project report using ONLY confirmed
project information.

CONFIRMED INFORMATION
=====================

{confirmedFactsText}

INFORMATION NOT PROVIDED
========================

{missingInformationText}

STRICT FACTUALITY REQUIREMENT
=============================

Do not invent project-specific information.

Do not select, assume, imply or introduce:

- algorithms
- AI models
- ML models
- datasets
- dataset sources
- dataset sizes
- training methods
- evaluation metrics
- accuracy values
- precision values
- recall values
- F1 scores
- experimental results
- sensors
- APIs
- mobile applications
- web interfaces
- image upload functionality
- deployment methods
- additional technologies
- additional implemented features

If information is missing, write:

[INFORMATION REQUIRED]

General academic background is allowed.

However, general knowledge must not be presented as an
implemented feature of this project.

Do not convert a possible future implementation into a
current implementation.

Do not use phrases such as:

"The system uses machine learning models."

"The system will use a machine learning model."

"The system would use a machine learning model."

"The system uses a dataset."

"The dataset will be collected."

"The dataset must be gathered."

"The model will be trained."

"The model has been trained."

"Once the model has been trained..."

"Python will be used for developing the AI model."

"Flask will be used to create a web interface."

"The system will provide classification results."

"The system is accurate."

"The system is robust."

"The system is reliable."

"The system is efficient."

unless the corresponding information is explicitly confirmed.

If an implementation detail is not confirmed, state that the
information has not yet been specified.

CONFIRMED TECHNOLOGIES
======================

{confirmedTechnologies}

Only the technologies listed above are confirmed.

REPORT STRUCTURE
================

Abstract
Introduction
Problem Statement
Objectives
Existing System
Proposed System
Methodology
Expected Results
Conclusion
Future Scope

FUTURE SCOPE
============

Future possibilities are allowed.

Use clearly future-oriented language such as:

"Future work could explore..."

"An extension could involve..."

"Future versions may consider..."

Future scope must not be presented as an implemented feature.

OUTPUT
======

Return only the report content.

Do not use Markdown formatting.
Do not add a title page.
Do not add asterisks.
Do not add explanations outside the report.
"""

    # ========================================================
    # FIRST AI GENERATION
    # ========================================================

    print("\nGenerating first draft...")

    try:

        reportText = callAI(prompt)

    except Exception as error:

        print("\nAI generation failed.")
        print("Reason:", error)
        print("Using safe deterministic report.")

        return createSafeReport(
            current_project_data
        )

    # ========================================================
    # SAFETY CORRECTION
    # ========================================================

    print("Applying factuality protection...")

    problems = checkForUnsupportedClaims(
        reportText,
        current_project_data
    )

    if problems:

        print(
            "Detected",
            len(problems),
            "unsupported claim(s)."
        )

        print("Applying deterministic correction...")

        reportText = applySafetyCorrection(
            reportText,
            current_project_data
        )
        
        reportText = cleanCorrectedReport(
    reportText
)

    # ========================================================
    # FINAL FACTUALITY CHECK
    # ========================================================

    print("Running final factuality check...")

    finalProblems = checkForUnsupportedClaims(
        reportText,
        current_project_data
    )

    # ========================================================
    # FALLBACK
    # ========================================================

    if finalProblems:

        print("\n" + "=" * 60)
        print("AI OUTPUT CONTAINED UNSUPPORTED INFORMATION")
        print("=" * 60)

        for problem in finalProblems:

            print(
                "WARNING:",
                problem
            )

        print("\nAI output rejected for safety.")
        print("Generating deterministic safe report...")

        reportText = createSafeReport(
            current_project_data
        )

        fallbackProblems = checkForUnsupportedClaims(
            reportText,
            current_project_data
        )

        if fallbackProblems:

            print(
                "\nWARNING: Safe fallback validation failed."
            )

            for problem in fallbackProblems:

                print(
                    "WARNING:",
                    problem
                )

            return None

        print(
            "\nSafe fallback report passed factuality check."
        )

    else:

        print("\nFactuality check PASSED.")

    return reportText