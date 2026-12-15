import pytest

from src import SensorTemperatura, SensorPressao, ColetorDados

def test_sensores_reg_e_alarmes():
    t1 = SensorTemperatura(tag="TI-101", faixa_min=20, faixa_max=90)
    p1 = SensorPressao(tag="PI-201", faixa_min=1.0, faixa_max=6.0)

    t1.registrar_leitura(85.5)
    assert t1.ultima_leitura == 85.5
    assert t1.em_alarme() is False
    
    t1.registrar_leitura(94.2)  # Deve entrar em alarme

    t1.registrar_leitura(94.2)
    assert t1.ultima_leitura == 94.2
    assert t1.em_alarme() is True
    
def test_sensor_pressao_converte_unidade():
    
    t1 = SensorTemperatura(tag="TI-101", faixa_min=0, faixa_max=100)
    t1.registrar_leitura(25.0)
    
    assert t1.ultima_leitura_fahrenheit() == pytest.approx(77.0)
    
def test_sensor_press_aceita_invalido():
    p1 = SensorPressao(tag="PI-201", faixa_min=1.0, faixa_max=6.0)
    p1.registrar_leitura(4.5)
    
    assert p1.ultima_leitura == 4.5
    assert p1.em_alarme() is False
    
def test_sensor_pressao_rejeita_neg():
    p1 = SensorPressao(tag="PI-201", faixa_min=1.0, faixa_max=6.0)
    
    with pytest.raises(ValueError):
        p1.registrar_leitura(-1)
        
def test_sensor_rejeita_leitura_n_numerica():
    t1 = SensorTemperatura(tag="TI-101", faixa_min = 20, faixa_max = 90)
    
    with pytest.raises(TypeError):
        t1.registrar_leitura("quente")
        
def test_coletor_lista_apenas_sensores_em_alarme():
        t1 = SensorTemperatura(tag="TI-101", faixa_min = 20, faixa_max = 90)
        p1 = SensorPressao(tag="PI-201", faixa_min = 1.0, faixa_max = 6.0)
        
        t1.registrar_leitura(94.2)
        p1.registrar_leitura(4.5)
    
        coletor = ColetorDados()
        coletor.adicionar_sensor(t1)
        coletor.adicionar_sensor(p1)

        alarmes = coletor.listar_alarmes()
        assert [s.tag for s in alarmes] == ["TI-101"]
        
def test_coletor_rejeita_objeto_dif_sensor():
    coletor = ColetorDados()
    
    with pytest.raises(TypeError):
        coletor.adicionar_sensor("Não sou um sensor.")