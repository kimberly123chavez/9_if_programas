#programa26
#kimberly chavez
valor=float(input("inserta precio de la entrada"))
edad=int(input("inserta tu edad"))
if(edad>=1)and(edad<=12):
    ope=valor*0.5
    print("el precio de la entrada es de.", ope)
if(edad>=13)and(edad<=17):
    oper=valor/100
    opera=oper*30
    print("el precio de la entrada es de.", opera)
if(edad>18)and(edad<=59):
 operac=valor/100
 operaci=operac*20
 print("el precio de la entrada es de.", operaci)
if(edad>60):
  print("La entrada es gratis")