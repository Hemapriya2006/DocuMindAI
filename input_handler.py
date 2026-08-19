# input_handler.py

def get_user_project_data():

    print("\n" + "=" * 60)
    print("DOCUMIND AI - PROJECT INFORMATION")
    print("=" * 60)

    title = input("\nProject Title: ").strip()

    domain = input("Domain: ").strip()

    description = input("Project Description: ").strip()

    technologies_input = input(
        "Technologies (comma separated): "
    ).strip()

    technologies = [
        tech.strip()
        for tech in technologies_input.split(",")
        if tech.strip()
    ]

    algorithm = input(
        "Algorithm (press Enter if not decided): "
    ).strip()

    model = input(
        "AI/ML Model (press Enter if not decided): "
    ).strip()

    dataset = input(
        "Dataset / Dataset Source (press Enter if not decided): "
    ).strip()

    training_method = input(
        "Training Method (press Enter if not decided): "
    ).strip()

    metrics_input = input(
        "Evaluation Metrics (comma separated, "
        "press Enter if not decided): "
    ).strip()

    metrics = [
        metric.strip()
        for metric in metrics_input.split(",")
        if metric.strip()
    ]

    results = input(
        "Experimental Results (press Enter if not available): "
    ).strip()

    return {
        "project": {
            "title": title,
            "domain": domain,
            "description": description
        },

        "technologies": technologies,

        "technical_details": {
            "algorithm": algorithm,
            "model": model,
            "dataset": dataset,
            "training_method": training_method
        },

        "evaluation": {
            "metrics": metrics,
            "results": results
        }
    }