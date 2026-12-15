## Problema: Sistema de Coleta de Dados de Sensores Industriais

Você precisa desenvolver um módulo simples em Python, usando Programação Orientada a Objetos, para representar sensores de uma linha industrial, registrar suas leituras e identificar condições de alarme.

---

### 1. Classe Base: `Sensor`

Crie uma classe genérica que represente qualquer sensor da planta.

* **Atributos de instância:**
* `tag`: código identificador do instrumento (ex: `"TI-101"`, `"PI-204"`).
* `unidade`: unidade de medida (ex: `"°C"`, `"bar"`).
* `faixa_min` e `faixa_max`: limites inferior e superior de operação normal.
* `_leituras`: lista interna (inicialmente vazia) para armazenar o histórico de valores coletados.


* **Métodos obrigatórios:**
* `registrar_leitura(valor)`: valida se `valor` é numérico (`int` ou `float`) e o adiciona ao histórico. Caso contrário, lança um `TypeError`.
* `ultima_leitura` (como `@property`): retorna o último valor registrado ou `None` caso ainda não existam leituras.
* `em_alarme()`: retorna `True` se a última leitura estiver fora do intervalo `[faixa_min, faixa_max]` e `False` caso esteja dentro da faixa (ou se não houver leituras).
* `__str__`: retorna um resumo legível, como `"[TI-101] Última leitura: 85.4 °C (NORMAL)"` ou `"(ALARME)"`.
* `__repr__`: retorna uma representação técnica útil para debug (ex: `Sensor(tag='TI-101', unidade='°C', faixa_min=0, faixa_max=100)`).



---

### 2. Subclasses Especializadas (Herança e Polimorfismo)

Crie duas subclasses que herdam de `Sensor`:

* **`SensorTemperatura`:**
* Define automaticamente a `unidade` como `"°C"` (usando `super().__init__`).
* Adiciona o método `ultima_leitura_fahrenheit()`, que retorna a última leitura convertida para °F (ou `None` se não houver leituras).


* **`SensorPressao`:**
* Define automaticamente a `unidade` como `"bar"`.
* Sobrescreve `registrar_leitura(valor)` para impedir pressões negativas (considerando pressão absoluta): se `valor < 0`, deve lançar um `ValueError`; caso contrário, delega o registro à classe pai via `super()`.



---

### 3. Classe Gerenciadora: `ColetorDados` (Composição)

Crie uma classe responsável por agrupar os sensores e gerar diagnósticos rápidos.

* **Atributo:** uma lista interna de sensores cadastrados.
* **Métodos obrigatórios:**
* `adicionar_sensor(sensor)`: adiciona o objeto à lista somente se ele for uma instância de `Sensor` (usando `isinstance`); caso contrário, lança `TypeError`.
* `listar_alarmes()`: retorna uma lista contendo apenas os sensores que estão atualmente com `em_alarme() == True`.
* `relatorio()`: imprime o `__str__` de cada sensor cadastrado.



---

### Cenário de Teste Esperado

Ao finalizar, seu código deve ser capaz de executar um fluxo semelhante a este sem erros:

```python
t1 = SensorTemperatura(tag="TI-101", faixa_min=20, faixa_max=90)
p1 = SensorPressao(tag="PI-201", faixa_min=1.0, faixa_max=6.0)

t1.registrar_leitura(85.5)
t1.registrar_leitura(94.2)  # Deve entrar em alarme

p1.registrar_leitura(4.5)   # Normal
# p1.registrar_leitura(-1)  # Deve lançar ValueError

coletor = ColetorDados()
coletor.adicionar_sensor(t1)
coletor.adicionar_sensor(p1)

coletor.relatorio()
print("Em alarme:", [s.tag for s in coletor.listar_alarmes()])

```

---

### Desafios Extras (Opcional)

Se quiser ir além depois de resolver a versão base:

1. **Construtor alternativo (`@classmethod`):** crie um método `from_config(cls, texto)` que receba uma string no formato `"TI-101;20;90"` e retorne uma instância configurada.
2. **Comparação (`__eq__`):** faça com que dois sensores sejam considerados iguais se possuírem a mesma `tag`, evitando que o `ColetorDados` cadastre sensores duplicados.