from sympy import *
print()
print("LABORATORIO 2")
print("_________________________________________________________________________")
print("Datos")
d1=2
d2=2
d3=1
d4=8
d5=2
d6=2
d7=7
d8=7
k=3
print("d1:", d1)
print("d2:", d2)
print("d3:", d3)
print("d4:", d4)
print("d5:", d5)
print("d6:", d6)
print("d7:", d7)
print("d8:", d8)
print("k:", k)
print()
print("_________________________________________________________________________")
print("Ejercicio 1")
print()
print("Sea tu RUT representado por los dígitos d1d2d3d4d5d6d7 − k. Considera la siguiente ecuación diferencial lineal homogénea de segundo orden:")
print()
print("d1y′′ + (d2 + d3)y′ + d4y = 0")
print()
print("Parte 1:")
print()
print("1. Define la variable simbólica r y encuentra las raíces de la ecuación característica asociada:")
print("d1r**2 + (d2 + d3)r + d4 = 0")
discriminante=((d2+d3)**2)-(4*d1*d4)
if discriminante>0:
    print("Como el discriminante es", discriminante  ," las raices son reales distintas")
if discriminante<0:
    print("Como el discriminante es ", discriminante  ," las raices son complejas")
if discriminante==0:
    print("Como el discriminante es ", discriminante  ," las raices son reales repetidas")

print("discriminante",discriminante)
r1=(-(d2+d3)-sqrt(discriminante))/(2*d1)
print("raiz 1:",r1)
r2=(-(d2+d3)+sqrt(discriminante))/(2*d1)
print("raiz 2:",r2)
print()
print("Parte 2")
print()
print("2. Basado en el tipo de raíces (reales distintas, reales repetidas o complejas), construye la solución general yh(x).")
print()
r1=(-(d2+d3)-sqrt(discriminante))/(2*d1)
real1=re(r1)
imaginaria1=im(r1)
print("raiz 1:",r1)
print("real:",real1)
print("imaginaria:",imaginaria1)
print()

print()
r2=(-(d2+d3)+sqrt(discriminante))/(2*d1)
real2=re(r2)
imaginaria2=im(r2)
print("raiz 2:",r2)
print("real:",real2)
print("imaginaria:",imaginaria2)
print()
print("Solucion general")
print("yh(x)=e^(",real2,"x)(C1*cos(",imaginaria2,"x)+C2*sin(",imaginaria2,"x))")
print()
print()
print("Parte 3")
print()
print("Utiliza la función dsolve() de sympy para verificar si la solución obtenida manualmente coincide con la del software.")
print()
x = symbols('x')
y = Function('y')
ecuacion_diferencial = Eq(d1*y(x).diff(x,2)+ (d2+d3)*y(x).diff(x)+ d4*y(x),0)
solucion = dsolve(ecuacion_diferencial)
print(solucion)
print()
print("_________________________________________________________________________")
print("Ejercicio 2")
print("Resuelve la siguiente ecuación diferencial no homogénea:")
print("y′′ + n1y = n2 cos(x)")
print()
print("_________________________________________________________________________")
print("Datos")
n1=9
n2=7
print("n1:", n1)
print("n2:", n2)
print()
print("_________________________________________________________________________")
print()
print("Parte 1")
print("Encuentra la solución homogénea yh(x)")
#y′′ + n1y = n2 cos(x)
x=symbols('x')
r=symbols('r')
y=exp(r*x)
y1=diff(y,x)
y2=diff(y,x,2)
ecuacion=y2+n1*y
igualdad=Eq(ecuacion,0)#r^2*e^rx+n1*e^rx=0
#r^2+n1=0
print("r^2+n1=0")
a=1
b=0
c=9
discriminante=(b**2)-(4*a*c)
print(discriminante)
if discriminante>0:
    print("Como el discriminante es", discriminante  ," las raices son reales distintas")
if discriminante<0:
    print("Como el discriminante es ", discriminante  ," las raices son complejas")
if discriminante==0:
    print("Como el discriminante es ", discriminante  ," las raices son reales repetidas")
r1=(-(b)-sqrt(discriminante))/(2*a)
real1=re(r1)
imaginaria1=im(r1)
print("raiz 1:",r1)
print("real:",real1)
print("imaginaria:",imaginaria1)
print()

print()
r2=(-(b)+sqrt(discriminante))/(2*a)
real2=re(r2)
imaginaria2=im(r2)
print("raiz 2:",r2)
print("real:",real2)
print("imaginaria:",imaginaria2)
print()
print("Solucion general homogenea")
#"yh(x)=e^(0x)(C1*cos(3x)+C2*sin(3x))"
print("yh(x)=(C1*cos(",imaginaria2,"x)+C2*sin(",imaginaria2,"x))")
print()
print("Parte 2")
print()
print("Implementa el método de coeficientes indeterminados:")
print("Propón una solución particular yp(x) = A cos(x) + B sin(x).")
print("Sustituye yp en la EDO y utiliza solve() para hallar los valores de las constantes A y B.")
A=symbols('A')
B=symbols('B')
x=symbols('x')
yp=A*cos(x)+B*sin(x)
yp1=diff(yp,x)#primera derivada
yp2=diff(yp,x,2)#segunda derivada

ecuacion=yp2+n1*yp
print(ecuacion)
ecuacionentera=Eq(ecuacion,n2*cos(x))#9*A*cos(x) + 9*B*sin(x) - (A*cos(x) + B*sin(x))=7*cos(x)
solucion_AB=solve(ecuacionentera,(A,B))#pide resolver las incognitas A y B de la ecuacion entera(igualdad)
A=solucion_AB[A]
print("A:", A)
B=solucion_AB[B]
print("B:", B)
print()
print(yp)
print()
print("Parte 3")
print()
print("Escribe la solución general y(x) = yh(x) + yp(x).")
print()
print("solucion general final: y(x)=C1*cos(",imaginaria2,"x)+C2*sin(",imaginaria2,"x)+",A,"cos(x)")



