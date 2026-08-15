from projectData import project_data


print("PROJECT INFORMATION")
print("====================")

print("Title:")
print(project_data["project"]["title"])

print("\nDescription:")
print(project_data["project"]["description"])

print("\nTechnologies:")
for technology in project_data["technologies"]:
    print("-", technology)

print("\nTechnical Details")

print("Algorithm:",
      project_data["technical_details"]["algorithm"])

print("Model:",
      project_data["technical_details"]["model"])

print("Dataset:",
      project_data["technical_details"]["dataset"])

print("Dataset Source:",
      project_data["technical_details"]["dataset_source"])

print("Training Method:",
      project_data["technical_details"]["training_method"])

print("\nEvaluation")

print("Metrics:",
      project_data["evaluation"]["metrics"])

print("Accuracy:",
      project_data["evaluation"]["accuracy"])

print("Results:",
      project_data["evaluation"]["results"])