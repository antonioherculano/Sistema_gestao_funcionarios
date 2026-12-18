from funcionario import Funcionario


class GestorFuncionario:
    def __init__(self):
        self.funcionarios = {}
    def cadastrar(self, funcionario: Funcionario):
        if not isinstance(funcionario, Funcionario):
            raise TypeError("Tipo incorreto! Utilize somente um objeto Funcionario!")
        if funcionario.id_funcionario in self.funcionarios:
            raise ValueError("Matrícula já cadastrada!")
        self.funcionarios[funcionario.id_funcionario] = funcionario