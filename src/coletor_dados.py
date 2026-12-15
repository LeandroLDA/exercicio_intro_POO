from src.sensor import Sensor

class ColetorDados:
    def __init__(self):
        self._sensores = []

    def adicionar_sensor(self, sensor):
        if not isinstance(sensor, Sensor):
            raise TypeError("Tipo inválido")
        if sensor in self._sensores:
            raise ValueError(f"Sensor com tag '{sensor.tag}' já cadastrado")
        self._sensores.append(sensor)
                
    def listar_alarmes(self):        
        alarmes = [s for s in self._sensores if s.em_alarme()]
        return alarmes
            
    def relatorio(self):
        for s in self._sensores:
            print(s)