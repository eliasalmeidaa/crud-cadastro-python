from flask import Flask, jsonify, request

#inicializando o flask no arquivo app
app = Flask(__name__)


@app.route('/main/cadastro', methods=['POST'])
def cadastro():
    dados = request.json
    return jsonify({'mensagem': 'Cliente Cadastrado!✅'}), 201

@app.route('/main/listar', methods= ['GET'])
def listar():
    cliente = []
    return jsonify(cliente)

@app.route('/main/editar', methods=['PUT'])
def editar():
    dados = request.json
    return jsonify({'mensagem': 'Dados atualizados!✅ '}), 200

@app.route('/main/deletar/<int:id>', methods=['DELETE'])
def deletar(id):
    return jsonify ({'mensagem': f'Cliente {id} deletado! ✅'}), 200

if __name__ == '__main__':
    app.run(debug = True)
