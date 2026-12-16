import time
from sklearn.linear_model import Ridge
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from src.models.prepare_data import prepare_train_test_data


def create_ridge_model():
    categorical_cols = [
        "store_id",
        "product_id",
        "month",
        "day_of_week"
    ]

    numeric_cols = [
        "day",
        "is_weekend",
        "lag_91",
        "lag_98",
        "lag_105",
        "lag_112",
        "lag_364",
        "rolling_mean_7",
        "rolling_mean_28"
    ]

    categorical_transformer = Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("onehot", OneHotEncoder(handle_unknown="ignore"))
    ])

    numeric_transformer = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler())
    ])

    preprocessor = ColumnTransformer([
        ("cat", categorical_transformer, categorical_cols),
        ("num", numeric_transformer, numeric_cols)
    ])

    model = Pipeline([
        ("preprocessor", preprocessor),
        ("regressor", Ridge(alpha=1.0))
    ])

    return model


if __name__ == "__main__":
    X_train, y_train, X_test, y_test = prepare_train_test_data()
    model = create_ridge_model()

    start_time = time.time()
    model.fit(X_train, y_train)
    training_time = time.time() - start_time

    y_pred = model.predict(X_test)

    mae = mean_absolute_error(y_test, y_pred)
    rmse = mean_squared_error(y_test, y_pred) ** 0.5
    wape = (abs(y_test - y_pred).sum() / abs(y_test).sum()) * 100
    r2 = r2_score(y_test, y_pred)

    print("Eğitim süresi:", round(training_time, 2), "saniye")
    print("MAE:", round(mae, 4))
    print("RMSE:", round(rmse, 4))
    print("WAPE (%):", round(wape, 2))
    print("R2:", round(r2, 4))