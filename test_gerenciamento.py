import pytest
from funcionario import Funcionario
from gerenciamento import GestorFuncionario


def test_inicializacao():
    gestor = GestorFuncionario()
    assert gestor.funcionarios == {}, "O dicionário não está vazio!" 

def test_funcionamento_do_cadastro():
    funcionario = Funcionario(1, "Antonio", "00000000000", "Gerente", 3100.00)
    gestor = GestorFuncionario()
    gestor.cadastrar(funcionario)
    assert funcionario.id_funcionario in gestor.funcionarios, "Não foi cadastrado!"
    assert gestor.funcionarios[funcionario.id_funcionario] is funcionario, "Não é o mesmo!"

def test_cadastro_multiplos():
    funcionario1 = Funcionario(1, "Antonio", "00000000000", "Gerente", 3100.00)
    funcionario2 = Funcionario(2, "Arthur", "00000000001", "Gerente", 3100.00)

    gestor = GestorFuncionario()
    gestor.cadastrar(funcionario1)
    gestor.cadastrar(funcionario2)
    assert len(gestor.funcionarios) == 2, "Não armazenou de forma correta!"
    assert gestor.funcionarios[funcionario1.id_funcionario] is funcionario1, "Não está igual!"
    assert gestor.funcionarios[funcionario2.id_funcionario] is funcionario2, "Não está igual!"

def test_tipo_objeto_incorreto():
    gestor = GestorFuncionario()
    with pytest.raises(TypeError):
        gestor.cadastrar("nome")

def test_duplicidade_matricula():
    funcionario1 = Funcionario(1,"antonio", "01000000000","gerente",3100)
    funcionario2 = Funcionario(1,"arthur","00200000000","analista", 4000)
    gestor = GestorFuncionario()
    gestor.cadastrar(funcionario1)
    with pytest.raises(ValueError):
        gestor.cadastrar(funcionario2)

def test_verificar_integridade():
    funcionario1 = Funcionario(1,"antonio", "01000000000","gerente",3100)
    funcionario2 = Funcionario(1,"arthur","00200000000","analista", 4000)
    gestor = GestorFuncionario()
    gestor.cadastrar(funcionario1)
    with pytest.raises(ValueError):
        gestor.cadastrar(funcionario2)
    assert gestor.funcionarios[funcionario1.id_funcionario] is funcionario1,"Ocorreu alteração!"
    assert len(gestor.funcionarios) == 1,"Ocorreu alteração na quantidade!"