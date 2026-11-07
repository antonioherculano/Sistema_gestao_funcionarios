import pytest
from funcionario import Funcionario

def test_id_funcionario():
    funcionario = Funcionario(1,"Antonio","00000000000", "gerente", 3100.00)
    assert type(funcionario.id_funcionario) == int
    assert funcionario.id_funcionario == 1

def test_nome():
    funcionario = Funcionario(1,"  ANTONIO ","00000000000", "gerente", 3100.00)
    assert funcionario.nome == "Antonio"

def test_cpf():
    funcionario = Funcionario(1,"Antonio","  00000000000   ", "gerente", 3100.00)
    assert funcionario.cpf == "00000000000"

def test_cargo():
    funcionario = Funcionario(1,"ANTONIO","00000000000", "   GERENTE  ", 3100.00)
    assert funcionario.cargo == "gerente"

def test_salario():
    funcionario = Funcionario(1,"Arthur", "12345678910", "analista", 3100.00)
    assert type(funcionario.salario) == float
    assert funcionario.salario == 3100.00

def test_ativo():
    funcionario = Funcionario(1,"Arthur", "12345678910", "analista", 4000.00)
    assert funcionario.ativo == True


#testes id_funcionarios
def test_id_funcionario_tipo_errado():
    with pytest.raises(TypeError):
        Funcionario("1","Antonio","00000000000","gerente",3100.00)

def test_id_funcionario_tipo_errado_false():
    with pytest.raises(TypeError):
        Funcionario(False,"Antonio","00000000000","gerente",3100.00)

def test_id_funcionario_negativo():
    with pytest.raises(ValueError):
        Funcionario(-1,"Antonio","00000000000","gerente",3100.00)

def test_id_funcionario_vazio():
    with pytest.raises(TypeError):
        Funcionario("","Antonio","00000000000","gerente",3100.00)

def test_id_funcionario_zero():
    with pytest.raises(ValueError):
        Funcionario(0,"Antonio","00000000000","gerente",3100.00)


#testes nome
def test_nome_tipo_errado():
    with pytest.raises(TypeError):
        Funcionario(1,True,"00000000000","gerente",3100.00)

def test_nome_vazio():
    with pytest.raises(ValueError):    
        Funcionario(1,"","00000000000","gerente",3100.00)
def test_nome_espaco():
    with pytest.raises(ValueError):    
        Funcionario(1,"    ","00000000000","gerente",3100.00)


#teste cpf
def test_cpf_tipo_errado():
        with pytest.raises(TypeError):
            Funcionario(1,"Antonio",True,"gerente",3100.00)

def test_cpf_qtd_errada():
    with pytest.raises(ValueError):
        Funcionario(1,"Antonio","000000","gerente",3100.00)

def test_cpf_vazio():
    with pytest.raises(ValueError):
        Funcionario(1,"Antonio","","gerente",3100.00)

def test_cpf_letras():
    with pytest.raises(ValueError):
        Funcionario(1,"Antonio","0000000000a","gerente",3100.00)


#teste cargo
def test_cargo_tipo_errado():
    with pytest.raises(TypeError):
        Funcionario(1,"Antonio","00000000000",True,3100.00)

def test_cargo_vazio():
    with pytest.raises(ValueError):    
        Funcionario(1,"Antonio","00000000000","",3100.00)

def test_cargo_espaco():
    with pytest.raises(ValueError):    
        Funcionario(1,"Antonio","00000000000","     ",3100.00)

#teste salario
def test_salario_negativo():
    with pytest.raises(ValueError):
        Funcionario(1,"Antonio","00000000000","gerente",-1000.00)

def test_salario_infinito():
    with pytest.raises(ValueError):
        Funcionario(1,"Antonio","00000000000","gerente",float("inf"))

def test_salario_nan():
    with pytest.raises(ValueError):
        Funcionario(1,"Antonio","00000000000","gerente",float("nan"))

def test_salario_tipo_inteiro():
    funcionario = Funcionario(1, "Antonio", "00000000000", "gerente", 3100)
    assert funcionario.salario == 3100.00
    assert type(funcionario.salario) is float
    
def test_salario_tipo_errado():
    with pytest.raises(TypeError):
        Funcionario(1,"Antonio","00000000000","gerente","3100")

def test_salario_tipo_errado_false():
    with pytest.raises(TypeError):
        Funcionario(1,"Antonio","00000000000","gerente",False)

def test_salario_zero():
    with pytest.raises(ValueError):
        Funcionario(1,"Antonio","00000000000","gerente",0)







