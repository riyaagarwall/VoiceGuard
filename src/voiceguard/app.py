
from flask import Flask, request, jsonify, render_template
from src.voiceguard.analyzer import analyze_transcript
from src.voiceguard.database import save_analysis

def create_app():
    app = Flask(__name__)

    @app.route("/")
    def home():
        return render_template("index.html")

    @app.route("/api/analyze", methods=["POST"])
    def analyze():
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({
                "status": "error",
                "message": "A valid JSON object is required."
            }), 400

        transcript = data.get("transcript")

        if not isinstance(transcript, str):
            return jsonify({
                "status": "error",
                "message": "Transcript must be a string."
            }), 400

        try:
            result = analyze_transcript(transcript)
            analysis_id = save_analysis(transcript, result)
            result["analysis_id"] = analysis_id
            return jsonify(result), 200

        except ValueError as error:
            return jsonify({
                "status": "error",
                "message": str(error)
            }), 400


    @app.route("/api/history", methods=["GET"])
    def analysis_history():
        from src.voiceguard.database import get_recent_analyses

        try:
            limit = request.args.get("limit", default=50, type=int)
            if limit < 1 or limit > 100:
                return jsonify({
                    "status": "error",
                    "message": "Limit must be between 1 and 100."
                }), 400
            records = get_recent_analyses(limit)
            return jsonify({
                "status": "success",
                "total": len(records),
                "history": records
            }), 200

        except Exception:
            app.logger.exception("Failed to retrieve audit history")
            return jsonify({
                "status": "error",
                "message": "Unable to retrieve audit history."
            }), 500


    @app.route("/health")
    def health():
        return jsonify({"status": "healthy"})

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=False, port=5000)
