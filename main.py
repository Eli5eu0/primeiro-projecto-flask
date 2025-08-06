from flask import Flask
from configuration import configure_all

# inicialização
app = Flask(__name__)

# configuração
configure_all(app)

# execução
app.run(debug = True)