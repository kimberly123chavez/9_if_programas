#programa7
#kimberly chavez
cant=float(input("Introduce la cantidad de productos"))
pre=float(input("Introduce el precio"))
total=cant*pre
if(total>=500):   #aplica el 20% de descuento
  ope=total*0.20
  opera=total-ope
  print("El precio es de$",opera)
if(total<500): #aplica el 10% de descuento
 operaci=total*0.10
 operacion=total-operaci
 print("El precio es de$",operacion)