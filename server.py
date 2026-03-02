#web server

from flask import Flask, request, jsonify
from engine import launch
from conf import (
    APP_HOST, APP_PORT,
    FORMAT_MSG, PARAMETERS_MSG
)

app = Flask(__name__)

@app.route("/search", methods=["GET"])
def search():           #Example:/search?file=data/example.txt&word=network and protocol
    file_path = request.args.get("file")
    searched_word = request.args.get("word")

    if not file_path or not searched_word:
        return jsonify({PARAMETERS_MSG}), 400

    try:
        results = launch(file_path, searched_word)
        return jsonify(results),200
    
    except FileNotFoundError as error:
        return jsonify({"error": str(error)}), 404

    except ValueError:
        return jsonify({"error": FORMAT_MSG}), 400
    
    except Exception as error:
        return jsonify({"error": str(error)}), 500


if __name__ == "__main__":
    app.run(
        host=APP_HOST,
        port=APP_PORT,
        threaded=True
    )