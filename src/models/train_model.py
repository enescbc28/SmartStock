from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from src.models.prepare_data import prepare_train_test_data


def create_hist_model():
    model = HistGradientBoostingRegressor(
        max_iter=100,
        learning_rate=0.1,
        max_leaf_nodes=31,
        random_state=42
    )

    return model


if __name__ == "__main__":
    X_train, y_train, X_test, y_test = prepare_train_test_data()

    model = create_hist_model()

    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)

    mae = mean_absolute_error(y_test, y_pred)
    rmse = mean_squared_error(y_test, y_pred) ** 0.5
    wape = (abs(y_test - y_pred).sum() / abs(y_test).sum()) * 100
    r2 = r2_score(y_test, y_pred)

    print("MAE:", round(mae, 4))
    print("RMSE:", round(rmse, 4))
    print("WAPE (%):", round(wape, 2))
    print("R2:", round(r2, 4))