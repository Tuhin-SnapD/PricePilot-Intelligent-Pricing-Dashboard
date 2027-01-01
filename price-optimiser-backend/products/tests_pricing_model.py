"""Tests for the price-ratio model that MLPriceOptimizer trains.

These run without Django: the model lives in ``products.advanced_optimization``,
which imports numpy and plimsoll only.
"""

import numpy as np

from products.advanced_optimization import GradientLinearRegression, MLPriceOptimizer, StandardScaler


def synthetic_products(count=60, seed=7):
    rng = np.random.default_rng(seed)
    products = []
    for index in range(count):
        cost = float(rng.uniform(20, 400))
        ratio = 1.4 + 0.3 * np.log1p(cost / 50.0) + rng.normal(0, 0.02)
        products.append(
            {
                "cost_price": cost,
                "selling_price": round(cost * ratio, 2),
                "stock_available": int(rng.integers(0, 500)),
                "units_sold": int(rng.integers(0, 300)),
                "customer_rating": float(rng.uniform(3.0, 5.0)),
                "category": ["Electronics", "Fashion", "Home", "Fitness", "Outdoor"][index % 5],
                "demand_forecast_value": float(rng.uniform(10, 200)),
            }
        )
    return products


def test_gradient_fit_recovers_least_squares_coefficients():
    rng = np.random.default_rng(3)
    features = rng.normal(size=(90, 3))
    targets = features @ np.array([2.0, -1.0, 0.5]) + 3.0

    model = GradientLinearRegression(epochs=800, learning_rate=0.05).fit(features, targets)

    assert np.allclose(model.coef_, [2.0, -1.0, 0.5], atol=1e-3)
    assert abs(model.intercept_ - 3.0) < 1e-3
    assert model.r2 > 0.999
    assert model.last_report.verdict == "safe"


def test_predict_accepts_one_row_and_many():
    rng = np.random.default_rng(4)
    features = rng.normal(size=(30, 2))
    targets = features @ np.array([1.5, -0.5]) + 2.0
    model = GradientLinearRegression().fit(features, targets)

    assert model.predict(features[0]).shape == (1,)
    assert model.predict(features).shape == (30,)
    assert abs(float(model.predict(features[0])[0]) - float(targets[0])) < 0.05


def test_scaler_standardises_each_column_separately():
    values = np.array([[1.0, 100.0], [2.0, 200.0], [3.0, 300.0]])
    scaled = StandardScaler().fit_transform(values)
    assert np.allclose(scaled.mean(axis=0), [0.0, 0.0], atol=1e-12)
    assert np.allclose(scaled.std(axis=0), [1.0, 1.0], atol=1e-12)


def test_optimizer_trains_and_predicts_within_the_observed_ratio_range():
    products = synthetic_products()
    optimizer = MLPriceOptimizer()
    optimizer.train_model(products)

    assert optimizer.is_trained
    assert optimizer.model.last_report.verdict == "safe"
    assert optimizer.model.r2 > 0.9

    product = products[0]
    price, confidence = optimizer.predict_optimal_price(product)
    observed = [p["selling_price"] / p["cost_price"] for p in products]
    assert min(observed) * product["cost_price"] * 0.9 <= price <= max(observed) * product["cost_price"] * 1.1
    assert 0.5 <= confidence <= 0.95


def test_optimizer_refuses_to_train_on_too_little_data():
    optimizer = MLPriceOptimizer()
    optimizer.train_model(synthetic_products(count=4))
    assert not optimizer.is_trained
    price, confidence = optimizer.predict_optimal_price(synthetic_products(count=1)[0])
    assert confidence == 0.0
