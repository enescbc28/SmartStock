from datetime import date
from flask import Flask, jsonify, request, render_template
from sqlalchemy import text
from database import get_engine


app = Flask(__name__)

MAX_FORECAST_DAYS = 91


def get_latest_model_run(connection):
    query = text("""
        SELECT model_run_id, forecast_start_date, forecast_end_date
        FROM model_runs
        WHERE status = 'success'
        ORDER BY trained_at DESC, model_run_id DESC
        LIMIT 1;
    """)

    return connection.execute(query).mappings().first()


@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")


@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({
        "message": "SmartStock-AI API is running!"
    })


@app.route("/api/forecast-period", methods=["GET"])
def get_forecast_period():
    engine = get_engine()

    try:
        with engine.connect() as connection:
            model_run = get_latest_model_run(connection)

            if model_run is None:
                return jsonify({
                    "error": "Başarılı model bulunamadı."
                }), 404

            return jsonify({
                "forecast_start_date": model_run["forecast_start_date"].isoformat(),
                "forecast_end_date": model_run["forecast_end_date"].isoformat()
            })

    except Exception as error:
        print("Tahmin dönemi getirilirken hata:", error)

        return jsonify({
            "error": "Tahmin dönemi getirilirken bir hata oluştu."
        }), 500

    finally:
        engine.dispose()


@app.route("/api/stores", methods=["GET"])
def get_stores():
    engine = get_engine()

    try:
        with engine.connect() as connection:
            model_run = get_latest_model_run(connection)

            if model_run is None:
                return jsonify({
                    "error": "Başarılı model bulunamadı."
                }), 404

            query = text("""
                SELECT DISTINCT store_id
                FROM sales_forecasts
                WHERE model_run_id = :model_run_id
                ORDER BY store_id;
            """)

            result = connection.execute(
                query,
                {"model_run_id": model_run["model_run_id"]}
            )

            stores = [row.store_id for row in result]

        return jsonify({"stores": stores})

    except Exception as error:
        print("Mağazalar getirilirken hata:", error)

        return jsonify({
            "error": "Mağazalar getirilirken bir hata oluştu."
        }), 500

    finally:
        engine.dispose()


@app.route("/api/products", methods=["GET"])
def get_products():
    store_id = request.args.get("store_id", type=int)

    if store_id is None or store_id <= 0:
        return jsonify({
            "error": "Geçerli bir store_id girilmelidir."
        }), 400

    engine = get_engine()

    try:
        with engine.connect() as connection:
            model_run = get_latest_model_run(connection)

            if model_run is None:
                return jsonify({
                    "error": "Başarılı model bulunamadı."
                }), 404

            query = text("""
                SELECT DISTINCT product_id
                FROM sales_forecasts
                WHERE model_run_id = :model_run_id
                AND store_id = :store_id
                ORDER BY product_id;
            """)

            result = connection.execute(
                query,
                {
                    "model_run_id": model_run["model_run_id"],
                    "store_id": store_id
                }
            )

            products = [row.product_id for row in result]

        return jsonify({
            "store_id": store_id,
            "products": products
        })

    except Exception as error:
        print("Ürünler getirilirken hata:", error)

        return jsonify({
            "error": "Ürünler getirilirken bir hata oluştu."
        }), 500

    finally:
        engine.dispose()


@app.route("/api/forecasts", methods=["GET"])
def get_forecasts():
    store_id = request.args.get("store_id", type=int)
    product_id = request.args.get("product_id", type=int)

    start_date_text = request.args.get("start_date")
    end_date_text = request.args.get("end_date")

    if (
        store_id is None or store_id <= 0
        or product_id is None or product_id <= 0
        or not start_date_text
        or not end_date_text
    ):
        return jsonify({
            "error": "Geçerli store_id, product_id, start_date ve end_date zorunludur."
        }), 400

    try:
        start_date = date.fromisoformat(start_date_text)
        end_date = date.fromisoformat(end_date_text)

    except ValueError:
        return jsonify({
            "error": "Tarihler YYYY-MM-DD formatında olmalıdır."
        }), 400

    if start_date > end_date:
        return jsonify({
            "error": "Başlangıç tarihi bitiş tarihinden sonra olamaz."
        }), 400

    if (end_date - start_date).days + 1 > MAX_FORECAST_DAYS:
        return jsonify({
            "error": f"Tek sorguda en fazla {MAX_FORECAST_DAYS} günlük tahmin alınabilir."
        }), 400

    engine = get_engine()

    try:
        with engine.connect() as connection:
            model_run = get_latest_model_run(connection)

            if model_run is None:
                return jsonify({
                    "error": "Başarılı model bulunamadı."
                }), 404

            if (
                start_date < model_run["forecast_start_date"]
                or end_date > model_run["forecast_end_date"]
            ):
                return jsonify({
                    "error": "Seçilen tarihler tahmin döneminin dışında."
                }), 400

            check_query = text("""
                SELECT EXISTS (
                    SELECT 1
                    FROM sales_forecasts
                    WHERE model_run_id = :model_run_id
                    AND store_id = :store_id
                    AND product_id = :product_id
                );
            """)

            combination_exists = connection.execute(
                check_query,
                {
                    "model_run_id": model_run["model_run_id"],
                    "store_id": store_id,
                    "product_id": product_id
                }
            ).scalar()

            if not combination_exists:
                return jsonify({
                    "error": "Bu mağaza ve ürün kombinasyonu bulunamadı."
                }), 404

            query = text("""
                SELECT store_id, product_id,
                       forecast_date, predicted_quantity
                FROM sales_forecasts
                WHERE model_run_id = :model_run_id
                AND store_id = :store_id
                AND product_id = :product_id
                AND forecast_date BETWEEN :start_date AND :end_date
                ORDER BY forecast_date;
            """)

            result = connection.execute(
                query,
                {
                    "model_run_id": model_run["model_run_id"],
                    "store_id": store_id,
                    "product_id": product_id,
                    "start_date": start_date,
                    "end_date": end_date
                }
            )

            forecasts = []

            for row in result:
                forecasts.append({
                    "store_id": row.store_id,
                    "product_id": row.product_id,
                    "forecast_date": row.forecast_date.isoformat(),
                    "predicted_quantity": float(row.predicted_quantity)
                })

        return jsonify({
            "model_run_id": model_run["model_run_id"],
            "count": len(forecasts),
            "forecasts": forecasts
        })

    except Exception as error:
        print("Tahminler getirilirken hata:", error)

        return jsonify({
            "error": "Tahminler getirilirken bir hata oluştu."
        }), 500

    finally:
        engine.dispose()


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )