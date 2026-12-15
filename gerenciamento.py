from funcionario import Funcionario

class GestorFuncionario:
    def __init__(self,id_funcionario,nome,cpf,cargo,salario):
        self.id_funcionario = id_funcionario
        self.nome = nome
        self.cpf = cpf
        self.cargo = cargo
        self.salario = salario
        {id_funcionario: nome, cpf, cargo, salario}