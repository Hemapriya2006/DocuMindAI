import requests

from projectData import project_data
from factValidator import buildFactInformation
from factValidator import buildMissingInformationText




def generate_report():

    confirmedFacts, missingInformation = buildFactInformation(
        project_data
    )

    missingInformationText = buildMissingInformationText(
        project_data
    )

    confirmedFactsText = "\n".join(
        "- " + fact
        for fact in confirmedFacts
    )

    prompt = f"""
You are DocuMind, an academic documentation assistant.

Generate an academic project report using ONLY the
confirmed information supplied below.

==================================================
CONFIRMED PROJECT INFORMATION
==================================================

{confirmedFactsText}

==================================================
INFORMATION NOT PROVIDED
==================================================

{missingInformationText}

==================================================
STRICT FACTUALITY RULE
==================================================

This is extremely important.

You MUST NOT invent project-specific information.

Do NOT assume or select:

- algorithms
- AI models
- machine learning models
- datasets
- dataset sources
- dataset sizes
- training methods
- evaluation metrics
- accuracy values
- experimental results
- hardware
- sensors
- APIs
- deployment methods
- libraries
- frameworks other than those explicitly provided

For example:

If the algorithm is missing, DO NOT choose CNN,
Random Forest, SVM, Decision Tree, etc.

If the dataset is missing, DO NOT invent a dataset
name, size, source, categories or number of images.

If evaluation metrics are missing, DO NOT select
precision, recall, F1-score or accuracy.

If experimental results are missing, DO NOT create
percentage values or claim successful results.

When project-specific information is missing, write:

[INFORMATION REQUIRED]

GENERAL KNOWLEDGE RULE
======================

You may explain general concepts about AI, waste
management, image classification and academic
documentation.

However, general knowledge MUST NOT be converted
into a project-specific implementation claim.

For example, these statements are NOT allowed when
the information has not been provided:

"The system uses CNN."

"The system uses deep learning."

"The model uses transfer learning."

"The system uses feature extraction."

"The system uses pre-trained models."

"The system uses sensors."

"The system uses real-time monitoring."

"The system uses a dataset."

Instead write:

"[INFORMATION REQUIRED]"

when describing an implementation detail that has
not been provided.

Do not use phrases such as:

"will use"
"will employ"
"will leverage"
"will implement"
"will integrate"

to introduce technologies, algorithms, models,
datasets, sensors or methods that have not been
explicitly confirmed.

==================================================
CONFIRMED TECHNOLOGIES
==================================================

The confirmed technologies are:

Python
Flask

Do not introduce additional technologies.

==================================================
REPORT STRUCTURE
==================================================

Generate the following sections:

1. Abstract
2. Introduction
3. Problem Statement
4. Objectives
5. Existing System
6. Proposed System
7. Methodology
8. Expected Results
9. Conclusion
10. Future Scope

==================================================
METHODOLOGY
==================================================

Do not invent an algorithm, dataset, model,
training procedure or evaluation procedure.

If those details are unavailable, clearly state:

[INFORMATION REQUIRED]

OBJECTIVES RULE
===============

Objectives must be derived ONLY from confirmed
project information.

Do not introduce objectives involving:

- a specific algorithm
- a specific model
- a dataset
- dataset testing
- accuracy
- evaluation metrics
- real-time monitoring
- sensors
- deployment methods

unless those details are explicitly provided.

==================================================
EXPECTED RESULTS
==================================================

No experimental results have been provided.

Therefore do NOT provide accuracy percentages,
precision values, recall values, F1-scores or other
numerical results.

Use:

[INFORMATION REQUIRED]

where appropriate.

==================================================
FUTURE SCOPE
==================================================

FUTURE SCOPE RULE
=================

Future scope may contain reasonable suggestions.

However, every such suggestion must clearly be
presented as a FUTURE POSSIBILITY.

Do not state that sensors, real-time monitoring,
new AI models, datasets, APIs, or other technologies
already exist in the proposed implementation.

Use phrases such as:

"Future work could explore..."
"An extension could involve..."
"Future versions may consider..."

Do not write:

"The system uses..."
"The proposed system includes..."
"The system will implement..."

unless explicitly confirmed.

==================================================
OUTPUT FORMAT
==================================================

Return only the report content.

Do NOT use Markdown syntax.

Do NOT use:

###
####
**
- 

Use plain text headings such as:

Abstract
Introduction
Problem Statement

Do not create a References section unless references
are actually provided.
"""

    payload = {
        "model": "qwen2.5:3b",
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(
        "http://localhost:11434/api/generate",
        json=payload
    )

    response.raise_for_status()

    result = response.json()

    reportText = result["response"]

    return reportText