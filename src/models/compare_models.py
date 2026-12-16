import time
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

from src.models.prepare_data import prepare_train_test_data
from src.models.train_model import create_hist_model
from src.models.random_forest import create_random_forest_model
from src.models.ridge_model import create_ridge_model
from src.models.decision_tree import create_decision_tree_model
from src.models.baseline import calculate_baseline


def calculate_metrics(y_test, y_pred):
    mae = mean_absolute_error(y_test, y_pred)
    rmse = mean_squared_error(y_test, y_pred) ** 0.5
    wape = (abs(y_test - y_pred).sum() / abs(y_test).sum()) * 100
    r2 = r2_score(y_test, y_pred)

    return mae, rmse, wape, r2


def evaluate_model(model_name, model, X_train, y_train, X_test, y_test):
    print(model_name, "eğitiliyor...")

    start_time = time.time()
    model.fit(X_train, y_train)
    training_time = time.time() - start_time

    prediction_start = time.time()
    y_pred = model.predict(X_test)
    prediction_time = time.time() - prediction_start

    mae, rmse, wape, r2 = calculate_metrics(y_test, y_pred)

    return {
        "MAE": mae,
        "RMSE": rmse,
        "WAPE": wape,
        "R2": r2,
        "Training Time": training_time,
        "Prediction Time": prediction_time
    }


if __name__ == "__main__":
    X_train, y_train, X_test, y_test = prepare_train_test_data()

    models = {
        "HistGradientBoosting": create_hist_model(),
        "Random Forest": create_random_forest_model(),
        "Ridge Regression": create_ridge_model(),
        "Decision Tree": create_decision_tree_model()
    }

    results = {}

    for model_name, model in models.items():
        results[model_name] = evaluate_model(
            model_name,
            model,
            X_train, y_train,
            X_test, y_test
        )

    baseline_start = time.time()
    baseline_pred = calculate_baseline(X_test)
    baseline_time = time.time() - baseline_start

    mae, rmse, wape, r2 = calculate_metrics(y_test, baseline_pred)

    results["Baseline"] = {
        "MAE": mae,
        "RMSE": rmse,
        "WAPE": wape,
        "R2": r2,
        "Training Time": 0,
        "Prediction Time": baseline_time
    }

    print("\n91 Günlük Model Karşılaştırması")

    for model_name, metrics in results.items():
        print("\nModel:", model_name)
        print("MAE:", round(metrics["MAE"], 4))
        print("RMSE:", round(metrics["RMSE"], 4))
        print("WAPE (%):", round(metrics["WAPE"], 2))
        print("R2:", round(metrics["R2"], 4))
        print("Eğitim süresi:", round(metrics["Training Time"], 2), "saniye")
        print("Tahmin suresi:", round(metrics["Prediction Time"], 4), "saniye")