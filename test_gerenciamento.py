import pytest
from funcionario import Funcionario
from gerenciamento import GestorFuncionario

"""Teste da Classe GestorFuncionario"""

def test_inicializacao():
    gestor = GestorFuncionario()
    assert gestor.funcionarios == {}, "O dicionário não está vazio!" 
""" teste do metodo cadastrar()"""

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

"""Teste do metodo buscar()"""

def test_buscar_funcionario():
    gestor = GestorFuncionario()
    funcionario = Funcionario(1, "Antonio", "00000000000", "Gerente", 3100.00)
    gestor.cadastrar(funcionario)
    busca = gestor.buscar(1)
    assert busca is funcionario, "Busca incorreta!"

def test_buscar_integridade_dados():
    gestor = GestorFuncionario()
    funcionario1 = Funcionario(1, "Antonio", "00000000000", "Gerente", 3100.00)
    funcionario2 = Funcionario(2, "Arthur", "00000003000", "Analista", 4000.00)
    gestor.cadastrar(funcionario1)
    gestor.cadastrar(funcionario2)
    gestor.buscar(1)
    with pytest.raises(KeyError):
        gestor.buscar(3)
    assert gestor.funcionarios[funcionario1.id_funcionario] is funcionario1, "Ocorreu alteracao!"
    assert gestor.funcionarios[funcionario2.id_funcionario] is funcionario2, "Ocorreu alteracao!"
    assert len(gestor.funcionarios) == 2, "A quantidade de cadastros foi alterada!"

def test_buscar_matricula_inexistente():
    gestor = GestorFuncionario()
    with pytest.raises(KeyError):
        gestor.buscar(1)

def test_buscar_tipo_string():
    gestor = GestorFuncionario()
    with pytest.raises(TypeError):
        gestor.buscar("1")

def test_buscar_tipo_bool():
    gestor = GestorFuncionario()
    with pytest.raises(TypeError):
        gestor.buscar(True)

def test_buscar_tipo_float():
    gestor = GestorFuncionario()
    with pytest.raises(TypeError):
        gestor.buscar(1.0)

def test_buscar_tipo_none():
    gestor = GestorFuncionario()
    with pytest.raises(TypeError):
        gestor.buscar(None)

def test_buscar_matricula_negativa():
    gestor = GestorFuncionario()
    with pytest.raises(ValueError):
        gestor.buscar(-1)

def test_buscar_matricula_zero():
    gestor = GestorFuncionario()
    with pytest.raises(ValueError):
        gestor.buscar(0)

"""Testes do método listar()"""

def test_listar_funcionarios():
    gestor = GestorFuncionario()
    funcionario1 = Funcionario(1,"Antonio","00012300012","gerente",4000)
    funcionario2 = Funcionario(2,"Leka","12300012300","dentista", 8100)
    gestor.cadastrar(funcionario1)
    gestor.cadastrar(funcionario2)
    lista = gestor.listar()
    assert len(lista) == 2, "Nao listou todos!"
    assert lista[0] is funcionario1, "Nao sao iguais!"
    assert lista[1] is funcionario2, "Nao sao iguais!"

def test_listar_lista_vazia():
    gestor = GestorFuncionario()
    assert gestor.listar() == [], "Nao esta vazia!"