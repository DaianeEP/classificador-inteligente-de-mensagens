from flask import Flask, jsonify, request
from src.llm import classificar_mensagem
import logging


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({
        "status": "online",
        "projeto": "Classificador Inteligente de Mensagens"
    })


@app.route("/classificar", methods=["POST"])
def classificar():

    dados = request.get_json(silent=True)

    if not dados:
        return jsonify({
            "erro": "JSON não enviado."
        }), 400

    texto = dados.get("texto", "").strip()

    if not texto:
        return jsonify({
            "erro": "Informe uma mensagem para classificação."
        }), 400

    try:

        logging.info(
            "Nova solicitação recebida."
        )

        categoria = classificar_mensagem(texto)

        logging.info(
            "Classificação realizada com sucesso."
        )

        return jsonify({
            "mensagem": texto,
            "categoria": categoria
        })

    except ValueError as erro:

        logging.error(str(erro))

        return jsonify({
            "erro": str(erro)
        }), 400

    except RuntimeError as erro:

        logging.error(str(erro))

        return jsonify({
            "erro": str(erro)
        }), 503

    except Exception as erro:

        logging.error(str(erro))

        return jsonify({
            "erro": "Erro interno inesperado."
        }), 500


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=8080
    )