from abc import ABC, abstractmethod
import itertools
ID_COUNTER = itertools.count(1)

class Empleado(ABC):
    _proyectos_activos = {}
    def __init__(self, nombre: str, salario_base: float):
        
        self.__nombre = nombre
        self.__id_empleado = next(ID_COUNTER)
        self.__salario_base = salario_base
        
        Empleado._proyectos_activos[self.__id_empleado] = []
    
    @property
    def nombre(self):
        return self.__nombre

    @property
    def id_empleado(self):
        return self.__id_empleado

    @property
    def salario_base(self):
        return self.__salario_base

    @property
    def proyectos_asignados(self):
        return Empleado._proyectos_activos.get(self.__id_empleado, [])
    
    @property
    @abstractmethod
    def limite_proyectos(self) -> int:
        pass
    @abstractmethod
    def calcular_salario(self) -> float:
        pass

    def mostrar_informacion(self):
        salario_total = self.calcular_salario()
        print(f"\n Información del Empleado ")
        print(f"Nombre: {self.nombre}")
        print(f"ID: {self.id_empleado}")
        print(f"Tipo: {self.__class__.__name__}")
        print(f"Salario Calculado: ${salario_total:,.2f}")
        print(f"Proyectos Asignados: {len(self.proyectos_asignados)} (Límite: {self.limite_proyectos})")
        if self.proyectos_asignados:
            print(f"Proyectos: {', '.join(p.nombre for p in self.proyectos_asignados)}")

    def asignar_proyecto(self, proyecto):
        if isinstance(self, Gerente) and proyecto.responsable is not None and proyecto.responsable.id_empleado == self.id_empleado:

            print(f" El Gerente {self.nombre} es el responsable del proyecto '{proyecto.nombre}' y no se asigna como miembro.")
            return
        
        if len(self.proyectos_asignados) >= self.limite_proyectos:
            raise ValueError(f"ERROR: El empleado {self.nombre} (ID: {self.id_empleado}) ya está en su límite de {self.limite_proyectos} proyectos activos.")
        
        if proyecto not in self.proyectos_asignados:
            self.proyectos_asignados.append(proyecto)
            print(f"{self.nombre} asignado al proyecto '{proyecto.nombre}'.")
        else:
            print(f"{self.nombre} ya está en el proyecto '{proyecto.nombre}'.")

class Desarrollador(Empleado):
    limite_proyectos = 3

    def __init__(self, nombre: str, salario_base: float, lenguajes: list, nivel: str):
        super().__init__(nombre, salario_base)
        self.__lenguajes = lenguajes
        self.__nivel = nivel 

    @property
    def lenguajes(self):
        return self.__lenguajes

    @property
    def nivel(self):
        return self.__nivel

    def calcular_salario(self) -> float:
        bono_nivel = 100.0
        if self.nivel == "Junior":
            bono_nivel = 200.0
        elif self.nivel == "SemiSenior":
            bono_nivel = 500.0
        elif self.nivel == "Senior":
            bono_nivel = 1000.0
        return self.salario_base + bono_nivel
    
    def mostrar_informacion(self):
        super().mostrar_informacion()
        print(f"Nivel: {self.nivel}")
        print(f"Lenguajes: {', '.join(self.lenguajes)}")

class Diseñador(Empleado):
    
    limite_proyectos = 2

    def __init__(self, nombre: str, salario_base: float, herramientas: list, especialidad: str):
        super().__init__(nombre, salario_base)
        self.__herramientas = herramientas
        self.__especialidad = especialidad 

    @property
    def herramientas(self):
        return self.__herramientas

    @property
    def especialidad(self):
        return self.__especialidad

    def calcular_salario(self) -> float:
        bono_herramientas = 150.0
        
        usa_figma = "Figma" in self.herramientas
        usa_ai_ps = any(h in ["Photoshop", "Illustrator"] for h in self.herramientas)
        usa_tres_o_mas = len(self.herramientas) >= 3

        if usa_figma:
            bono_herramientas += 300.0
        if not usa_figma and (self.herramientas == ["Photoshop"] or self.herramientas == ["Illustrator"]):
             bono_herramientas += 200.0
        elif usa_ai_ps and not usa_figma and len(self.herramientas) == 1:
             bono_herramientas += 200.0
        if usa_tres_o_mas:
             bono_herramientas += 400.0
        bono_herramientas = 50.0
        if usa_figma:
            bono_herramientas += 300.0
        if len(self.herramientas) == 1 and ("Photoshop" in self.herramientas or "Illustrator" in self.herramientas) and not usa_figma:
            bono_herramientas += 200.0
        if usa_tres_o_mas:
            bono_herramientas += 400.0
        
        return self.salario_base + bono_herramientas
    
    def mostrar_informacion(self):
        super().mostrar_informacion()
        print(f"Especialidad: {self.especialidad}")
        print(f"Herramientas: {', '.join(self.herramientas)}")

class Gerente(Empleado):
   
    limite_proyectos = 0
    
    def __init__(self, nombre: str, salario_base: float, departamento: str):
        super().__init__(nombre, salario_base)
        self.__departamento = departamento
        self.__equipo = [] 
    @property
    def departamento(self):
        return self.__departamento

    @property
    def equipo(self):
        return self.__equipo

    def agregar_al_equipo(self, empleado: Empleado):

        if isinstance(empleado, (Desarrollador, Diseñador)):
            self.__equipo.append(empleado)
            print(f"{empleado.nombre} agregado al equipo del Gerente {self.nombre}.")
        else:
            print(f"[ERROR] Solo se pueden agregar Desarrolladores o Diseñadores al equipo. Se intentó agregar a un {empleado.__class__.__name__}.")

    def calcular_salario(self) -> float:
        total_salarios_equipo = sum(e.calcular_salario() for e in self.equipo)
        bono_gerente = total_salarios_equipo * 0.15
        return self.salario_base + bono_gerente
    
    def mostrar_informacion(self):
        super().mostrar_informacion()
        print(f"Departamento: {self.departamento}")
        print(f"Equipo a Cargo: {len(self.equipo)} empleados")
        if self.equipo:
            nombres_equipo = [e.nombre for e in self.equipo]
            print(f"Miembros: {', '.join(nombres_equipo)}")

class Proyecto:
    def __init__(self, nombre: str, presupuesto: float, responsable: Gerente = None):
        self.__nombre = nombre
        self.__presupuesto = presupuesto
        self.__empleados = [] 
        self.__responsable = responsable 
    # Getters 
    @property
    def nombre(self):
        return self.__nombre

    @property
    def presupuesto(self):
        return self.__presupuesto
    
    @property
    def empleados(self):
        return self.__empleados

    @property
    def responsable(self):
        return self.__responsable

    def agregar_empleado(self, empleado: Empleado):

        if empleado in self.empleados:
            print(f"[ERROR] El empleado {empleado.nombre} ya está asignado al proyecto '{self.nombre}'.")
            return
        try:
            
            empleado.asignar_proyecto(self)
            
            if empleado not in self.empleados:
                 self.__empleados.append(empleado)
        
        except ValueError as e:
            print(e) 
            return

    def costo_total(self) -> float:
       
        total_costo = sum(e.calcular_salario() for e in self.empleados)
        return total_costo

    def viabilidad(self) -> bool:
        
        es_viable = self.costo_total() <= self.presupuesto * 0.7
        
        costo = self.costo_total()
        limite = self.presupuesto * 0.7
        
        print(f"\n Viabilidad del Proyecto '{self.nombre}' ")
        print(f"Presupuesto: ${self.presupuesto:,.2f}")
        print(f"Costo Total de Salarios: ${costo:,.2f}")
        print(f"Límite de Viabilidad (70%): ${limite:,.2f}")
        print(f"Viable: {es_viable}")

        return es_viable
# 4. Requisitos adicionales
def procesar_empleados(lista_empleados: list):

    print("Procesamiento Integral del Empleado")
  
    for empleado in lista_empleados:
        empleado.mostrar_informacion()

# 5. Prueba del sistema
print("Proyecto de Gestion")

print("\n 1. Creación de la ficha del empleado sueldo y salario ")

gerente1 = Gerente("Francisco Primera", 3000.00, "Innovación")

dev1 = Desarrollador("Ismael Navarro", 2500.00, ["Python", "JavaScript"], "Senior")
dev2 = Desarrollador("Jesus Beta", 2000.00, ["Java"], "Junior")

designer1 = Diseñador("Reinier Yanes", 2200.00, ["Figma", "Photoshop", "Illustrator"], "UI")
designer2 = Diseñador("Mary Soler", 1800.00, ["Illustrator"], "Gráfico") 

gerente1.agregar_al_equipo(dev1)
gerente1.agregar_al_equipo(dev2)
gerente1.agregar_al_equipo(designer1)

gerente1.agregar_al_equipo(gerente1) 

print("\n 2. Creación de Proyectos ")
proyecto_alfa = Proyecto("Crear una API Integral", 50000.00, responsable=gerente1)
proyecto_beta = Proyecto("Pasarela de Pago", 15000.00)
proyecto_gama = Proyecto("Conciliacion Bancaria", 3000.00)

print("\n 3. Asignación de Empleados ")

proyecto_alfa.agregar_empleado(dev1) 
proyecto_beta.agregar_empleado(dev1) 
proyecto_alfa.agregar_empleado(dev1) 

proyecto_alfa.agregar_empleado(dev2) 
proyecto_beta.agregar_empleado(dev2) 

proyecto_alfa.agregar_empleado(designer1)
proyecto_beta.agregar_empleado(designer1) 

proyecto_alfa.agregar_empleado(designer2) 

proyecto_alfa.agregar_empleado(gerente1) 

lista_de_personal = [gerente1, dev1, dev2, designer1, designer2]
procesar_empleados(lista_de_personal)

print("\n 4. Viabilidad de Proyectos ")
proyecto_alfa.viabilidad()
proyecto_beta.viabilidad()
proyecto_gama.viabilidad()
print("\n 5. Prueba de Captura de Error por Límite")

proyecto_gama.agregar_empleado(dev1) 

proyecto_delta = Proyecto("Delta Final", 10000.00)
proyecto_delta.agregar_empleado(dev1) 

print("\n Verificación Final del Estado de DEV1 (Debe tener 3 proyectos) ")
dev1.mostrar_informacion()
print("\n SISTEMA DE GESTIÓN FINALIZADAS")
