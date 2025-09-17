#programa8
#kimberly chavez
dias=int(input("cuantos dias trabajaste"))
sueldo=int(input("cuanto te pagan al dia"))
total=dias*sueldo
ex=(input("trabajaste dias extra? si o no"))
diasex=int(input("cuantos dias extra  trabajaste"))
diasextra=int(input("cuantos te pagan el dia extra?"))
if(ex=="si"):
  opera=diasex*diasextra
  operacion=opera+total
  print("Tu sueldo es de$",operacion)
else:
  print("Tu sueldo es de$", total)
