from modelos.perro import Perro
from modelos.gato import Gato
from servicios.refugio import Refugio

refugio = Refugio()

refugio.agregar(Perro("Firulais"))
refugio.agregar(Gato("Michi"))

refugio.hacer_sonar_todos()