import pygame
import sys
import random

pygame.init()

ANCHO = 800
ALTO = 600
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Ensayo gamificado de Programación")

# Colores
BLANCO = (255, 255, 255)
NEGRO = (0, 0, 0)
AZUL = (50, 100, 255)
VERDE = (0, 180, 0)
ROJO = (200, 0, 0)
VERDE_CLARO = (150, 255, 150)
ROJO_SUAVE = (255, 150, 150)

# Colores dinámicos de fondo
colores_fondo = [
    (220, 220, 220),  # gris
    (200, 230, 255),  # azul claro
    (220, 255, 220)   # verde claro
]

# Fuentes
fuente_titulo = pygame.font.SysFont(None, 42)
fuente_texto = pygame.font.SysFont(None, 30)

# Preguntas
preguntas = [
    {
        "pregunta": "¿Qué estructura repite acciones?",
        "opciones": [("Variable", False), ("Bucle", True), ("Lista", False), ("Función", False)]
    },
    {
        "pregunta": "¿Qué almacena datos?",
        "opciones": [("Condicional", False), ("Bucle", False), ("Variable", True), ("Evento", False)]
    },
    {
        "pregunta": "¿Qué permite tomar decisiones?",
        "opciones": [("Condicional", True), ("Lista", False), ("Variable", False), ("Texto", False)]
    },
    {
        "pregunta": "En Python, ¿cuál es la principal característica de una Tupla()?",
        "opciones": [("Es inmutable", True), ("Se puede cambiar", False), ("solo es para números", False), ("Debe ir sola", False)]
    },
    {
        "pregunta": "¿Qué valor devuelve len([1, 2, 3])?",
        "opciones": [("1", False), ("2", False), ("3", True), ("0", False)]
    }
]

indice = 0
puntaje = 0
mensaje = ""
color_mensaje = NEGRO
respondido = False
mostrar_final = False

# Botones
botones = []
inicio_y = 220
for i in range(4):
    rect = pygame.Rect(200, inicio_y + i * 80, 400, 50)
    botones.append(rect)

reloj = pygame.time.Clock()
ejecutando = True

#Probando con un color por defecto
color_actual = colores_fondo[0]

#Hacer que las preguntas sean aleatorias
random.shuffle(preguntas)


while ejecutando:
    reloj.tick(60)

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutando = False

        # Click en opciones
        if evento.type == pygame.MOUSEBUTTONDOWN and not respondido and not mostrar_final:
            pos = pygame.mouse.get_pos()

            for i, rect in enumerate(botones):
                if rect.collidepoint(pos):
                    _, es_correcta = preguntas[indice]["opciones"][i]

                    if es_correcta:
                        mensaje = "¡Correcto!"
                        color_mensaje = AZUL
                        puntaje += 1
                        #CAMBIAR COLOR DE FONDO A VERDE
                        color_actual = VERDE_CLARO
                    else:
                        mensaje = "Incorrecto!!!!"
                        color_mensaje = ROJO
                        #CAMBIAR COLOR DE FONDO A ROJO claro
                        color_actual = ROJO_SUAVE
                    respondido = True

        # Avanzar con ESPACIO
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_SPACE and respondido:
                respondido = False
                mensaje = ""
                indice += 1

                if indice >= len(preguntas):
                    mostrar_final = True
                else:
                    #Esta línea sirve para ir cambiando el fondo por pregunta
                    color_actual = colores_fondo[indice % len(colores_fondo)]

    # Fondo dinámico
    if not mostrar_final:
        #Este if sirve para poner el color general de la pregunta
        if respondido:
            
            pantalla.fill(color_actual)
            
        else:
            #Esta línea hace que no se desborde el indice a pesar de solo tener tres colores.
            pantalla.fill(colores_fondo[indice % len(colores_fondo)])
    else:
        pantalla.fill((240, 240, 180))  # fondo final

    if not mostrar_final:
        # Título
        titulo = fuente_titulo.render("Ensayo gamificado de Programación", True, NEGRO)
        pantalla.blit(titulo, (175, 10))

        # Pregunta
        texto_preg = fuente_texto.render(preguntas[indice]["pregunta"], True, NEGRO)
        pantalla.blit(texto_preg, (120, 120))

        # Opciones
        for i, rect in enumerate(botones):
            texto_opcion, _ = preguntas[indice]["opciones"][i]

            pygame.draw.rect(pantalla, AZUL, rect)
            pygame.draw.rect(pantalla, NEGRO, rect, 2)

            texto = fuente_texto.render(texto_opcion, True, BLANCO)
            pantalla.blit(texto, (rect.x + 20, rect.y + 12))

        # Mensaje
        texto_resultado = fuente_texto.render(mensaje, True, color_mensaje)
        #AGREGANDO UNA VARIABLE PARA QUE EL MENSAJE SALGA CENTRADO
        rect_resultado = texto_resultado.get_rect(center =(ANCHO // 2, 530))
        pantalla.blit(texto_resultado, rect_resultado)

        # Instrucción
        if respondido:
            instruccion = fuente_texto.render("Presiona ESPACIO para continuar", True, NEGRO)
            #centrar este mensaje 
            rect_instruccion = instruccion.get_rect(center=(ANCHO//2, 570))
            pantalla.blit(instruccion, rect_instruccion)

    else:
        # Pantalla final
        titulo = fuente_titulo.render("Resultado Final", True, NEGRO)
        pantalla.blit(titulo, (300, 200))

        resultado = fuente_texto.render(f"Puntaje: {puntaje} / {len(preguntas)}", True, AZUL)
        pantalla.blit(resultado, (320, 280))

    pygame.display.flip()

pygame.quit()
sys.exit()
