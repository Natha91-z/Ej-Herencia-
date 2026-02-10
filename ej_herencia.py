class Animal:
    def comer(self) :
        print("El animal come")
        
    def dormir(self) :
        print("El animal duerme")
        
class Perro(Animal) :
    def hacer_sonido(self) :
        print("El perro ladra")
        
#prueba de la clase Perro
print("Clase Padre, soy un Animal")
animal1 = Animal()
animal1.comer() 
animal1.dormir()

print("\nClase Hija, soy un Perro")
perro1 = Perro()
perro1.comer()  # Heredado de Animal
perro1.dormir()  # Heredado de Animal
perro1.hacer_sonido()  # Método específico de Perro