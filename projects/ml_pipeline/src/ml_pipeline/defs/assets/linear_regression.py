import dagster as dg
import duckdb
import pandas as pd
from sklearn.linear_model import LinearRegression

DUCKDB_PATH = "/tmp/dbt_ml_demo.duckdb"


@dg.asset(
    deps=[dg.AssetKey(["customer_features"])],
    automation_condition=dg.AutomationCondition.on_cron("*/5 * * * *").replace(
    old=dg.AutomationCondition.all_deps_updated_since_cron("*/5 * * * *"),
    new=dg.AutomationCondition.all_deps_updated_since_cron("*/10 * * * *"),
    ),
)
def linear_regression_predictions(context: dg.AssetExecutionContext) -> None:
    """Train a linear regression model on customer features and write predictions."""
    conn = duckdb.connect(DUCKDB_PATH)

    df = conn.execute(
        "select customer_id, num_orders, avg_order_amount, days_as_customer, total_spend "
        "from main.customer_features"
    ).fetchdf()

    feature_cols = ["num_orders", "avg_order_amount", "days_as_customer"]
    X = df[feature_cols]
    y = df["total_spend"]

    model = LinearRegression()
    model.fit(X, y)

    predictions = model.predict(X)
    r2_score = model.score(X, y)

    results = pd.DataFrame({
        "customer_id": df["customer_id"],
        "predicted_total_spend": predictions,
    })

    conn.execute("drop table if exists main.linear_regression_predictions")
    conn.execute(
        "create table main.linear_regression_predictions as select * from results"
    )
    conn.close()

    context.log.info(f"Model R² score: {r2_score:.4f}")
    context.log.info(f"Wrote {len(results)} predictions to DuckDB")
