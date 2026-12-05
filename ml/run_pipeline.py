
from ml.data_validation import validate_dataset
from ml.data_preprocessing import preprocess_dataset
from ml.eda import run_eda
from ml.train_test_split import create_train_test_split

from ml.model_training import train_models
from ml.model_evaluation import evaluate_models
from ml.model_error_analysis import analyze_model_errors
from ml.model_comparison import compare_models

from ml.hyperparameter_tuning import tune_models
from ml.model_selection import select_best_model
from ml.save_model import save_selected_model
from ml.mlflow_experiment import log_selected_model


def run_pipeline():

    print("\n======================================")
    print(" PEOPLESPHERE AUTOMATED ML PIPELINE")
    print("======================================")

    # Step 1: Validate raw dataset
    validate_dataset()

    # Step 2: Preprocess dataset
    preprocess_dataset()

    # Step 3: Run EDA
    run_eda()

    # Step 4: Create train-test split
    create_train_test_split()

    # Step 5: Train models once
    training_result = train_models()

    # Step 6: Model evaluation
    evaluate_models(training_result)

    # Step 7: Error analysis
    analyze_model_errors(training_result)

    # Step 8: Model comparison
    compare_models(training_result)

    # Step 9: Hyperparameter tuning
    tuning_data = {
        "X_train": training_result["X_train"],
        "y_train": training_result["y_train"],
        "X_test": training_result["X_test"],
        "y_test": training_result["y_test"]
    }

    best_models, tuning_results = tune_models(tuning_data)

    # Step 10: Model selection
    selection_result = select_best_model(
        best_models,
        tuning_results
    )

    # Step 11: Save selected model
    save_selected_model(selection_result)

    print("\n======================================")
    print(" ML PIPELINE COMPLETED SUCCESSFULLY")
    print("======================================")

    # Step 12: MLflow Tracking
    run_id = log_selected_model(
        selection_result,
        training_result
    )

    # Step 13: Save selected model
    save_selected_model(selection_result)

if __name__ == "__main__":
    run_pipeline()
