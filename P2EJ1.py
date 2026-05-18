# Ejercicio 1 
#Total medicamentos mensual $60.000
#Despacho 8.000

#edad

flag_edad = False

while flag_edad == False:
    try: 
        edad = int(input("Ingrese su edad:  "))
        if edad <= 0 : 
            print ("El número ingresado debe ser mayor a 0")
        else: flag_edad = True 
    except:
        print ("Debe ingresar un número entero")


#tramo

flag_tramo = True

while flag_tramo == True:
     tramo = input("Ingrese si su tramo es (A, B , C o D ): ").upper()
     if tramo != "A" and tramo != "B" and tramo != "C" and tramo != "D":
            print ("Debe ingresar un tramo válido")
     else: flag_tramo = False
  

medicamentos_mensual= 60000
despacho = 8000

descuento_medicamentos = 0
descuento_despacho = 0

Valor_final_medicamentos = 0
Monto_final_despacho = 0 



#descuento medicamentos

if edad <=30:
     if tramo == "A" or tramo == "B":
          descuento_medicamentos = 0.18
          descuento_despacho = 0.10
     else: 
          descuento_medicamentos = 0.12


elif 31 <= edad <= 60:
     if tramo == "A" or tramo == "B":
          descuento_medicamentos = 0.12
     else:
          descuento_medicamentos = 0.08


#descuento despacho 
if edad >= 55:
     if tramo == "A" or tramo == "B":
          descuento_despacho = 0.05

descuento_total_medicamentos = medicamentos_mensual * descuento_medicamentos
Valor_final_medicamentos = medicamentos_mensual - descuento_total_medicamentos

descuento_total_despacho = despacho * descuento_despacho
Monto_final_despacho = despacho - descuento_total_despacho

total_compra = Valor_final_medicamentos + Monto_final_despacho

print (f"El valor total de sus medicamentos es : {Valor_final_medicamentos}")
print (f"El valor final de su despacho es: {Monto_final_despacho}")
print (f"Monto total: {total_compra}")
     
     


