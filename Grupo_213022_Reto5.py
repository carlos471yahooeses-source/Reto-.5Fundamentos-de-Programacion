#-----------------------------------------------------------------------------------------------------------------
# Estudiante: Carlos Alberto Ballesteros
# Fundamentos de Programacion
# Identificacion: 17417377
# Programa: Ingenieria Electrónica
# Grupo: 213022
# Proyecto: Fase 5- Evaluacion Final POA
#-----------------------------------------------------------------------------------------------------------------

LIMITE = 40
def Procesar(Matriz):
    Datos = []
    for Fila in Matriz:
        Nombre, *Horas = Fila
        Total = sum(Horas)
        Estado = 'Sobretiempo' if Total > LIMITE else 'Horario Estándar'
        Datos.append((Nombre, Horas, Total, Estado))
    return Datos
def imprimir(Datos):
    sep = '=' * 60
    print('\n' + sep)
    print(' REPORTE DE HORAS SEMANALES ')
    print(sep)
    print(f"{'Recurso':<12} | {'Lun':>3} {'Mar':>3} {'Mié':>3} {'Jue':>3} {'Vie':>3} | {'Total':>5} | {'Estado'}")
    print('-' * 66)
    for n, h, t, e in Datos:
        print(f"{n:<12} | {h[0]:>3} {h[1]:>3} {h[2]:>3} {h[3]:>3} {h[4]:>3} | {t:>5} | {e}")
    print(sep + '\n')
if __name__ == '__main__':
    Matriz = [
        ["Carlos", 9, 9, 8, 9, 8],
        ["Ana",    8, 8, 8, 8, 8],
        ["Luis",   6, 7, 6, 7, 6],
        ["Elena", 10, 9,10,10, 9]
    ]
    imprimir(Procesar(Matriz))
    