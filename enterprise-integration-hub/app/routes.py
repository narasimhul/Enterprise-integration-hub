from flask import Blueprint, jsonify, request
from app.aggregator import aggregate_responses
from app.transformer import transform_data

api_bp = Blueprint("api", __name__)


@api_bp.route("/health", methods=["GET"])
def health_check():
    """Health check endpoint."""
    return jsonify({"status": "ok", "message": "Enterprise Integration Hub is running"}), 200


@api_bp.route("/route", methods=["POST"])
def route_request():
    """
    Route an incoming request to one or more external APIs
    based on the 'target' field in the JSON body.

    Expected body:
    {
        "target": "weather" | "news" | "jokes",
        "params": { ... }
    }
    """
    body = request.get_json()
    if not body or "target" not in body:
        return jsonify({"error": "Missing 'target' in request body"}), 400

    target = body["target"]
    params = body.get("params", {})

    result = aggregate_responses(target, params)
    return jsonify(result), 200


@api_bp.route("/aggregate", methods=["POST"])
def aggregate():
    """
    Aggregate responses from multiple API targets in one call.

    Expected body:
    {
        "targets": ["weather", "news"],
        "params": { "city": "Bengaluru" }
    }
    """
    body = request.get_json()
    if not body or "targets" not in body:
        return jsonify({"error": "Missing 'targets' list in request body"}), 400

    targets = body["targets"]
    params = body.get("params", {})

    aggregated = {}
    for target in targets:
        aggregated[target] = aggregate_responses(target, params)

    return jsonify({"aggregated_results": aggregated}), 200


@api_bp.route("/transform", methods=["POST"])
def transform():
    """
    Transform raw JSON data from one format to a normalized schema.

    Expected body:
    {
        "source_format": "weather_api" | "news_api" | "jokes_api",
        "data": { ... }
    }
    """
    body = request.get_json()
    if not body or "source_format" not in body or "data" not in body:
        return jsonify({"error": "Missing 'source_format' or 'data' in request body"}), 400

    transformed = transform_data(body["source_format"], body["data"])
    return jsonify({"transformed": transformed}), 200
