class Sensor:
    def __init__(self, tag, unidade, faixa_min, faixa_max):
        self.tag = tag
        self.unidade = unidade
        self.faixa_min = faixa_min
        self.faixa_max = faixa_max
        self.leituras = []
        
    @classmethod
    def from_config(cls, texto):
        tag, faixa_min, faixa_max = texto.split(";")
        sensor = cls(tag = tag.strip(), faixa_min = float(faixa_min), faixa_max = float(faixa_max))
        return sensor
        
    def __eq__(self, other):
        if not isinstance (other, Sensor):
            return NotImplemented
        return self.tag == other.tag
                        
    def registrar_leitura(self, valor):
        if not isinstance(valor, (int, float)):
            raise TypeError(f"O valor deve ser numérico.")
        else:
            self.leituras.append(valor)
            
    @property
    def ultima_leitura(self):
        if self.leituras:
            return  self.leituras[-1]
        else:
            return None
    
    def em_alarme(self):
        if self.ultima_leitura is None:
            return False
        
        return (self.ultima_leitura > self.faixa_max) or (self.ultima_leitura < self.faixa_min)
    
    def __str__(self):
        if self.em_alarme():
            return f"{self.tag} - Última leitura: {self.ultima_leitura} {self.unidade}, (ALARME)."
        else:
            return f"{self.tag} - Última leitura: {self.ultima_leitura} {self.unidade}, (Normal)."
    
    def __repr__(self):
        return f"Sensor(tag={self.tag!r}, unidade={self.unidade!r}, faixa_min={self.faixa_min}, faixa_max={self.faixa_max})"

class SensorPressao(Sensor):
    def  __init__(self, tag, faixa_min, faixa_max):
        super().__init__(tag=tag, unidade="bar", faixa_min=faixa_min, faixa_max=faixa_max)
        
    def registrar_leitura(self, valor):
        if not isinstance(valor, (int, float)):
            raise TypeError("O valor deve ser numérico.")
        if valor < 0:
            raise ValueError("Erro de leitura, valor negativo.")
        super().registrar_leitura(valor)
    
class SensorTemperatura(Sensor):
    def __init__(self, tag, faixa_min, faixa_max):
        super().__init__(tag=tag, unidade = "°C", faixa_min=faixa_min, faixa_max=faixa_max)        
        
    def ultima_leitura_fahrenheit(self):
        if self.ultima_leitura is None:
            return None
                
        temp_fht = (self.ultima_leitura * 9 / 5) + 32
        return temp_fht
        