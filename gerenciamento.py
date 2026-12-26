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

    def buscar(self, id_funcionario):
        if type(id_funcionario) is not int:
            raise TypeError("Tipo incorreto! O id_funcionario precisa ser inteiro!")
        if id_funcionario <= 0:     
            raise ValueError("O id_funcionario deve ser maior que zero!")
        if id_funcionario not in self.funcionarios:
            raise KeyError("Chave não cadastrada! Tente novamente!")
        return self.funcionarios[id_funcionario]

    def listar(self):
        return list(self.funcionarios.values())
